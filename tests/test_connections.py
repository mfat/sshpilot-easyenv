"""A machine as an sshPilot connection."""

import subprocess

import pytest

from plugin_loader import load

conn = load("connections")


def machine(uuid="AbC123", title="node", password="", user="easyenv"):
    return {"uuid": uuid, "title": title, "recipe": "Ubuntu", "state": "running",
            "user": user, "password": password}


def test_machines_are_reached_through_the_gateway_with_a_key():
    data = conn.connection_data("dev", machine(password="pw"))
    assert "proxy_command" not in data  # sshPilot's daemon drops that field
    lines = data["extra_ssh_config"].splitlines()
    assert lines[0] == ("ProxyCommand ssh -o StrictHostKeyChecking=accept-new -o LogLevel=ERROR "
                        "-o ExitOnForwardFailure=yes -W %h:%p easyenv@ssh.easyenv.io")
    assert "StrictHostKeyChecking accept-new" in lines
    assert data["hostname"] == "AbC123.box.easyenv.io"
    assert data["port"] == 22
    # The gateway takes keys only; a password connection turned them off.
    assert (data["auth_method"], data["password"]) == (0, "")
    assert "PubkeyAuthentication" not in data["extra_ssh_config"]


def test_the_username_the_api_gives_is_used():
    assert conn.connection_data("dev", machine(user="dev"))["username"] == "dev"


def test_one_machine_is_named_after_its_workspace_and_several_are_numbered():
    assert conn.nicknames("dev", [machine("a")]) == {"a": "dev"}
    names = conn.nicknames("dev", [machine("b", "node"), machine("a", "node"), machine("c", "db")])
    assert names == {"a": "dev-node-1", "b": "dev-node-2", "c": "dev-db"}


def test_machines_the_api_named_after_the_workspace_are_not_named_twice():
    # create_body names them dev-1, dev-2.
    names = conn.nicknames("dev", [machine("a", "dev-1"), machine("b", "dev-2")])
    assert names == {"a": "dev-1", "b": "dev-2"}


def test_nicknames_are_destinations_ssh_accepts():
    assert conn.nicknames("My lab / v2", [machine("a")]) == {"a": "My-lab-v2"}
    assert conn.alias("--x") == "x"
    assert conn.alias(" ") == "easyenv"


class Info:
    def __init__(self, nickname):
        self.nickname = nickname


class Ctx:
    def __init__(self, existing=(), add_raises=False):
        self.saved = {n: {} for n in existing}
        self.add_raises = add_raises
        self.groups = []
        self.calls = []

    def list_connections(self):
        return [Info(n) for n in self.saved]

    def add_connection(self, data):
        self.calls.append(("add", data["nickname"]))
        if self.add_raises:
            self.saved[data["nickname"]] = {}
            raise RuntimeError("CONNECTION_ALREADY_EXISTS")
        self.saved[data["nickname"]] = data

    def update_connection(self, nickname, data):
        self.calls.append(("update", nickname))
        if nickname not in self.saved:
            return False
        self.saved[nickname] = data
        return True

    def create_group(self, name):
        return "g1"

    def add_connection_to_group(self, nickname, group):
        self.groups.append((nickname, group))
        return True


def test_an_existing_connection_is_updated_not_added_again():
    ctx = Ctx(existing=["dev"])
    conn.upsert(ctx, conn.connection_data("dev", machine()))
    assert ctx.calls == [("update", "dev")]


def test_a_connection_made_meanwhile_is_updated_after_the_add_fails():
    ctx = Ctx(add_raises=True)
    conn.upsert(ctx, conn.connection_data("dev", machine()))
    assert ctx.calls == [("add", "dev"), ("update", "dev")]
    assert ctx.saved["dev"]["hostname"] == "AbC123.box.easyenv.io"


def test_saving_one_machine_of_several_keeps_every_nickname_and_groups_it():
    view = {"title": "lab", "machines": [machine("a", "web"), machine("b", "db")]}
    ctx = Ctx()
    names = conn.save_workspace(ctx, view, only="b")
    assert names == {"a": "lab-web", "b": "lab-db"}
    assert list(ctx.saved) == ["lab-db"]
    assert ctx.groups == [("lab-db", "g1")]


def test_the_copied_command_is_the_dashboards():
    assert conn.ssh_command_line("AbC123", "dev") == \
        "ssh -J easyenv@ssh.easyenv.io dev@AbC123.box.easyenv.io"


@pytest.mark.skipif(subprocess.run(["which", "ssh"], capture_output=True).returncode != 0,
                    reason="no ssh client")
def test_ssh_reads_the_written_host_block(tmp_path):
    nickname = conn.nicknames("my dev", [machine()])["AbC123"]
    data = conn.connection_data(nickname, machine())
    config = tmp_path / "config"
    body = "\n".join(f"    {line}" for line in data["extra_ssh_config"].splitlines())
    # As sshPilot writes it, and run the way sshPilot runs it: by nickname.
    config.write_text(f'Host {nickname}\n    HostName {data["hostname"]}\n'
                      f'    User {data["username"]}\n{body}\n')
    out = subprocess.run(["ssh", "-G", "-F", str(config), nickname],
                         capture_output=True, text=True, check=True).stdout
    proxy = next(l for l in out.splitlines() if l.startswith("proxycommand "))
    assert proxy.endswith("-W %h:%p easyenv@ssh.easyenv.io")
    assert "hostname abc123.box.easyenv.io" in out.lower()


# --- the connection list follows the workspaces ------------------------------

class Saved:
    """A ConnectionInfo as ctx.list_connections gives it."""

    def __init__(self, nickname, host):
        self.nickname, self.host = nickname, host


def ws(title, state, *machines):
    return {"title": title, "state": state, "machines": list(machines)}


def mstate(uuid, title, state="running"):
    m = machine(uuid, title)
    m["state"] = state
    return m


def test_the_state_names_are_the_models():
    model = load("model")
    assert (conn.RUNNING, conn.STARTING) == (model.RUNNING, model.STARTING)


def test_every_running_machine_is_added_and_ended_ones_removed():
    views = [ws("lab", "running", mstate("a", "web"), mstate("b", "db")),
             ws("old", "ended", mstate("c", "node", "ended"))]
    existing = [Saved("old", conn.host("c")), Saved("mine", "example.com")]
    add, delete = conn.plan_sync(views, existing, conn.ALL_RUNNING)
    assert [n for n, _d in add] == ["lab-web", "lab-db"]
    assert add[0][1]["hostname"] == "a.box.easyenv.io"
    assert delete == ["old"]                # never "mine": not an EasyEnv host


def test_with_none_listed_every_easyenv_connection_goes():
    views = [ws("lab", "running", mstate("a", "web"), mstate("b", "db"))]
    existing = [Saved("lab-web", conn.host("a")), Saved("mine", "example.com")]
    assert conn.plan_sync(views, existing, conn.NONE) == ([], ["lab-web"])


def test_an_sshpilot_without_unsaved_connections_keeps_the_opened_ones():
    views = [ws("lab", "running", mstate("a", "web"), mstate("b", "db"))]
    existing = [Saved("lab-web", conn.host("a")), Saved("gone", conn.host("z"))]
    assert conn.plan_sync(views, existing, conn.NONE, unsaved=False) == ([], ["gone"])


def test_a_starting_workspace_keeps_its_machines_and_adds_none_yet():
    views = [ws("lab", "starting", mstate("a", "web", "starting"))]
    existing = [Saved("lab", conn.host("a"))]
    assert conn.plan_sync(views, existing, conn.ALL_RUNNING) == ([], [])
    views = [ws("new", "running", mstate("b", "node", "starting"))]
    assert conn.plan_sync(views, [], conn.ALL_RUNNING) == ([], [])


def test_a_machine_already_listed_or_a_nickname_taken_is_not_added():
    views = [ws("dev", "running", mstate("a", "node")),
             ws("web", "running", mstate("b", "node"))]
    existing = [Saved("renamed", conn.host("a")),      # listed under another name
                Saved("web", "web.example.com")]       # someone else's nickname
    assert conn.plan_sync(views, existing, conn.ALL_RUNNING) == ([], [])


def test_a_workspace_gone_from_the_account_takes_its_machines_away():
    existing = [Saved("dev", conn.host("a"))]
    assert conn.plan_sync([], existing, conn.ALL_RUNNING) == ([], ["dev"])


class SyncCtx(Ctx):
    def __init__(self, existing=(), can_delete=True):
        super().__init__()
        self.listed = list(existing)
        self.deleted = []
        if can_delete:
            self.delete_connection = lambda n: self.deleted.append(n) or True

    def list_connections(self):
        return self.listed


def test_sync_deletes_and_adds_and_says_what_it_added():
    ctx = SyncCtx([Saved("old", conn.host("c"))])
    added = conn.sync(ctx, [ws("lab", "running", mstate("a", "web"))], conn.ALL_RUNNING)
    assert added == ["lab"] and ctx.deleted == ["old"]
    assert ctx.calls == [("add", "lab")]


def test_an_sshpilot_that_cannot_delete_still_gets_the_new_machines():
    ctx = SyncCtx([Saved("old", conn.host("c"))], can_delete=False)
    added = conn.sync(ctx, [ws("lab", "running", mstate("a", "web"))], conn.ALL_RUNNING)
    assert added == ["lab"]


def test_one_failed_save_does_not_stop_the_rest():
    class Failing(SyncCtx):
        def add_connection(self, data):
            if data["nickname"] == "lab-web":
                raise RuntimeError("no")
            super().add_connection(data)

        def update_connection(self, nickname, data):
            return False

    ctx = Failing()
    views = [ws("lab", "running", mstate("a", "web"), mstate("b", "db"))]
    assert conn.sync(ctx, views, conn.ALL_RUNNING) == ["lab-db"]


def test_a_single_machine_opened_goes_in_the_easyenv_group_too():
    class Named(Ctx):
        def create_group(self, name):
            self.group_name = name
            return "g1"

    ctx = Named()
    conn.save_workspace(ctx, {"title": "dev", "machines": [machine("a", "node")]})
    assert ctx.group_name == "EasyEnv" and ctx.groups == [("dev", "g1")]


def test_the_gateway_hop_does_not_print_the_gateways_banner():
    """The gateway greets every client with "Add your public key ..."
    before it checks the key; the hop runs with LogLevel=ERROR so that
    greeting does not land in the terminal."""
    data = conn.connection_data("dev", machine())
    proxy = next(line for line in data["extra_ssh_config"].splitlines()
                 if line.startswith("ProxyCommand"))
    assert "-o LogLevel=ERROR" in proxy and proxy.endswith("-W %h:%p easyenv@ssh.easyenv.io")


def test_saved_connections_of_an_older_format_are_rewritten_once():
    ctx = SyncCtx([Saved("lab-web", conn.host("a")), Saved("mine", "example.com")])
    views = [ws("lab", "running", mstate("a", "web"), mstate("b", "db"))]
    conn.sync(ctx, views, conn.NONE, rewrite=False)
    assert ("update", "lab-web") not in ctx.calls
    ctx = SyncCtx([Saved("lab-web", conn.host("a")), Saved("mine", "example.com")])
    conn.sync(ctx, views, conn.ALL_RUNNING, rewrite=True)
    assert ("update", "lab-web") in ctx.calls and ("update", "mine") not in ctx.calls
