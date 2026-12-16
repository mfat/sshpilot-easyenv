<!-- Source: https://easyenv.io/docs/concepts -->
<!-- Saved: 2026-12-17 -->

# Core concepts

Lab, machine, recipe, stack, template, test, interview, question, Engineering Challenge, account, plan: the words EasyEnv uses, in one place.

These are the words the dashboard, the CLI and these docs use. Where the API or the CLI uses another name for the same thing, it says so.

## Lab

A **lab** is a set of machines that start, run and stop together, with the people who can open them and a duration. A web app's lab might hold an app server, a database and a cache. Labs live under **Engineering** > **Labs**; a lab has a status (Not Started, Starting up, Running, Terminated, Failed or Archived). In the API and the CLI a lab is a `workspace`.

## Machine

A **machine** is a real Linux virtual machine in a lab. It has a name, the recipe it was built from, its stacks and its resources (vCPU, memory, disk). You reach it from the console, through EasyEnv: no VPN, no open port. In the API and the CLI a machine is also called a `box`.

## Recipe

A **recipe** is what a machine is built from: an operating system, or an operating system with a service set up (PostgreSQL, Docker, Grafana, a Kubernetes cluster, an AI model). The same recipe gives the same machine in a lab, a course or an interview. Browse them in the [catalog](https://easyenv.io/catalog).

## Stack

A **stack** is a tool installed on top of a recipe: a language, VS Code, Claude, a desktop, a Docker image, a GitHub repository, a Kubernetes add-on. Add stacks when you build a machine, or later to a running machine from the console. See [Machines, recipes and stacks](https://easyenv.io/docs/workspaces/machines-recipes).

## Template

A **template** is a saved set of machines (recipes, stacks and resources). Step 1 of the lab wizard lists EasyEnv's templates and, under **My account**, the ones your team saved with **Save as template**. See [Templates](https://easyenv.io/docs/workspaces/templates).

## System Design Lab

A **System Design Lab** is an architecture drawn on a canvas, with no machines behind it: clouds, services and the lines between them, a YAML view of the same design, and a simulation of traffic and failures. See [System Design Lab](https://easyenv.io/docs/workspaces/system-design).

## Test

A **test** is a reusable assessment: its questions, the machines a candidate gets for the hands-on ones, a time limit and how it is scored. Build it once under **Interview** > **Tests** and send it to every candidate for the job. In the API and the CLI a test is an `Interview`.

## Interview

An **interview** is one test sent to one candidate: who, when, by which deadline, and the result. It runs either live, with you and the candidate in the same lab, or as a take-home assignment the candidate does in their own time while EasyEnv records it for you to review. In the API and the CLI an interview is an `InterviewItem`.

## Question

A **question** is one part of a test. The types are a hands-on challenge on a real machine, Single-choice, Multi-choice, True-False, Text-based, Whiteboard and System design. See [Add questions](https://easyenv.io/docs/interviews/questions).

## Engineering Challenge

An **Engineering Challenge** is a machine with something broken or missing on purpose, and a check that tells when it is fixed: for example, PostgreSQL is down and the check is that `pg_isready -h localhost` succeeds. You find them under **Engineering** > **Challenges** to practise on, and as hands-on questions in a test.

## Account

An **account** is your team: its members and their roles, the plan, the labs, tests and templates. One person can belong to several accounts and switch between them from the menu at the top right of the dashboard, or with `easyenv account use`.

## Plan

An account's **plan** sets how many machines a lab can have, how big they can be, how long a lab can run, and which features and recipes are included. See **Account** > **Plan & billing** and the [pricing page](https://easyenv.io/pricing).
