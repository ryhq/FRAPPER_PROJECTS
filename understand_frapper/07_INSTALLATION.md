# FRAPPER INSTALLATION ON KALI LINUX

## Step 1: Setup Environment

* Install prerequisites (Python, Node.js, Redis, MariaDB/MySQL, Yarn) [Click here](./07_01_Prerequisites.md).
* Install Frappe Bench (the command-line tool to manage apps) [Click here](./07_02_Install_Frappe_Bench.md).
* Create a new bench and start the server. [Click here](./07_02_Install_Frappe_Bench.md#step-2-create-a-new-bench).

## Step 2: Create Your First App

* Use `bench new-app` to generate an app. [See simple use-case example](./08_SIMPLE_USE_CASE_APP.md).
* Install the app on a site (Frappe runs apps inside sites).

## Step 3: Build Something Simple

* Add a **Doctype** (like a database table + API + UI in one).
* Example: “Task Manager” with fields: Title, Description, Status.
* Use the auto-generated forms and lists to interact with your app.

## Step 4: Explore Extras

* Add a custom field type (Date, Select, etc.).
* Play with API endpoints (`/api/resource/...`).

👉 By the end, you’ll have a running Frappe app where you can add and manage tasks (or any idea you prefer).