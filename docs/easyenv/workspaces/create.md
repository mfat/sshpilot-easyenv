<!-- Source: https://easyenv.io/docs/workspaces/create -->
<!-- Saved: 2026-12-17 -->

# Create a lab

The Create New Lab wizard in three steps: pick a template, configure the machines, then name the lab, invite people and create it. AI Assist can fill the form from a sentence.

## Open the wizard

On the Labs page, click **New Lab**. The **Create New Lab** page has three steps: **Starting point**, **Build your lab** and **Review & create**.
dashboard.easyenv.io/engineering/acme/labs/createFrom a template to a running lab: pick Python Dev Env, name the lab, tick Start the Lab after Create and click Create & Start.

## Step 1: Starting point

Pick a template: a ready-made set of machines. **Quick start** has the common ones (Ubuntu, Docker, Python Dev Env, Kubernetes); below it, templates are grouped by subject, each group with **See all**. Narrow the list with the search field, the category chips, or **My account** for the templates your team saved. **Custom Lab** starts with no machines.
dashboard.easyenv.io/engineering/acme/labs/create[ (opens the full-size picture)](https://easyenv.io/static/docs/labs/wizard-templates.webp)Step 1. Picking a template takes you to step 2 with its machines in place.

## AI Assist

Not sure which template fits? Click **AI Assist**, describe the environment in a sentence (or click one of the examples under the field) and click **Generate**. It picks machines from the recipe catalog and lists them for you to review; **Apply** puts them in the form. Nothing is created until you click Create. When the catalog has nothing that matches, it says so and shows the nearest machines instead.
dashboard.easyenv.io/engineering/acme/labs/create[ (opens the full-size picture)](https://easyenv.io/static/docs/labs/ai-assist.webp)AI Assist turns a sentence into machines from the catalog. You review them before they reach the form.

## Step 2: Build your lab

Each machine in the lab is a card: its recipe, the stacks on it with their versions, and its vCPU, memory and disk. The pencil changes a machine, the copy icon duplicates it and the bin removes it. **Add Machine** adds another. The counter next to Machines shows how many your plan allows.
dashboard.easyenv.io/engineering/acme/labs/create[ (opens the full-size picture)](https://easyenv.io/static/docs/labs/configure-machines.webp)Two machines: one from the Python Dev Env template, one added by hand with VS Code, Claude and a desktop.

## The Add a Machine dialog

**Add Machine** opens a dialog in three steps: Pick a Recipe, Add Stacks and Resources. From the second step on, the **Add Machine** button at the bottom adds the machine with defaults for the steps you skip.

### Pick a Recipe

**Base OS & Images** are plain operating systems (Ubuntu, Rocky Linux, Debian). **Recipes** are machines with something set up already: a database, Docker, Grafana, an AI model and more. Search, or filter with the tag chips; the (i) on a tile describes it. A lock means your plan does not include it.
dashboard.easyenv.io/engineering/acme/labs/create[ (opens the full-size picture)](https://easyenv.io/static/docs/labs/add-machine-recipe.webp)Pick a Recipe. Clicking a tile moves on to Add Stacks.

### Add Stacks

Name the machine (the name shows on it in the console), then click the stacks to add. Added stacks are listed under **Added**, where a stack with settings shows them: the desktop asks which desktop (XFCE, i3 or GNOME Flashback), GitHub asks for a repository. Stacks that do not fit the recipe are greyed out: the Kubernetes ones need a Kubernetes recipe, and **Desktop** needs Ubuntu 26.04.
dashboard.easyenv.io/engineering/acme/labs/create[ (opens the full-size picture)](https://easyenv.io/static/docs/labs/add-machine-stacks.webp)VS Code, Claude and Desktop on an Ubuntu 26.04 machine. The desktop's setting picks XFCE.

### Resources

Set vCPU, memory and storage with the sliders. The low end is what the recipe needs, the high end your plan's cap. Stacks need room too: when they need more memory than the machine has, its card in step 2 says so. The **GPU** slider stays locked until a GPU is reserved for you; use the **Contact us** link under it.
dashboard.easyenv.io/engineering/acme/labs/create[ (opens the full-size picture)](https://easyenv.io/static/docs/labs/add-machine-resources.webp)Resources. Memory is raised to 3 GB here so the desktop has room.

## Step 3: Review & create

- **Lab Name**: what the card and the console show.
- **Duration**: in minutes or hours. The lab stops when it runs out.
- **Cloud Provider**: leave it on **Auto** unless the machines must run somewhere in particular.
- **Start the Lab after Create**: off by default, because a running lab spends plan time. Ticked, the button reads **Create & Start**. Left off, it reads **Create** and the lab waits as Not Started until you click Start on its card.
- **Members & access**: invite people by email with a role, and see who has access already (you as Owner, and everyone in the account). See [Sharing and members](https://easyenv.io/docs/workspaces/sharing).
dashboard.easyenv.io/engineering/acme/labs/create[ (opens the full-size picture)](https://easyenv.io/static/docs/labs/finalize.webp)With Start the Lab after Create ticked, the button says what it will do: Create & Start.

## Reset lab

The wizard keeps your draft if you reload or close the tab, and brings it back when you return. **Reset lab** at the top throws the draft away and starts over.

## From the CLI
```sh
# Create a lab from a template and wait until it is running
easyenv workspace create \
  --template python-dev-single \
  --name checkout-api \
  --ttl 8h \
  --wait
```

See [the CLI reference for labs](https://easyenv.io/docs/cli/workspaces).

## Troubleshooting

- **Next is greyed out in step 2**: the lab is over your plan (too many machines, or a machine too big). The message above the buttons says which.
- **A stack is greyed out**: it does not fit the recipe. Its (i) says what it needs.
- **The lab Failed**: open **Audit** on its card to see which machine failed and why, then **Clone** it to try again.
