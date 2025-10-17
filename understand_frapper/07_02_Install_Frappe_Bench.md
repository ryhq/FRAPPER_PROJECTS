# Frappe Bench Installation

Perfect! 🎉 Now that the prerequisites are done, let’s install **Frappe Bench**, which is the CLI tool that manages sites and apps.

---
# Table of Contents

1. [What Is Frappe Bench?](#what-is-frappe-bench)

   * [Applications](#applications)
   * [Sites](#sites)
   * [Key Benefits](#key-benefits)
2. [Step 1: Install Bench CLI](#step-1-install-bench-cli)

   * [Install Using Python Virtual Environment](#use-a-python-virtual-environment-recommended)
   * [Check Installation](#check-installation)
3. [Step 2: Create a New Bench](#step-2-create-a-new-bench)

   * [Command Options](#command-options)
   * [Directory Structure](#directory-structure)
4. [Step 3: Move into the Bench Folder](#step-3-move-into-the-bench-folder)
5. [Step 4: Create Your First Site](#step-4-create-your-first-site)

   * [MySQL Root Password](#mysql-root-password)
   * [Administrator Password](#administrator-password)
6. [Step 5: Start the Development Server](#step-5-start-the-development-server)
7. [Next Steps](#next-steps)

   * [Create Your First Simple App](#create-your-first-simple-app)
8. [Example Bench Creation Output](#example-bench-creation-output)

---

You can paste this at the top of your document and link the sections using the corresponding anchor tags. Let me know if you'd like help with anything else!

---
## What Is Frappe Bench?

Frappe Bench is a powerful command-line tool designed to simplify the management of Frappe [applications](#applications) and [sites](#sites). It streamlines tasks such as creating, updating, and managing installations. With Frappe Bench, you can effortlessly build a development environment, create new sites, and manage multiple applications within a single workspace.

In Frappe, **applications** and **sites** have distinct roles:

- #### **Applications**:
  Think of an application as a self-contained software package (or module) that adds functionality. For example, the popular ERP system called ERPNext is built as a Frappe application. It contains specific doctypes (data models), pages, and business logic. 

  ##### **Did you Know?**

  Frappe is an app managed by bench!

  Yes, Frappe is also treated as an app. When you run the command ` bench init my-bench`, it clones the Frappe source code into your bench directory, managing it like any other application. This setup allows you to use Frappe as the core framework while adding and managing additional apps on the same bench.

- #### **Sites**:
  A site is an instance or deployment that uses one or more Frappe applications. Each site typically has its unique database and configuration. You can host multiple sites on a single Bench, each running the same or different applications.
For example, you might have two sites:
  - `acme.example.com` hosting ERPNext for Acme Corporation.
  - `demo.example.com` serving as a demo version of ERPNext for potential customers.

  This separation allows you to update your applications independently while maintaining isolated environments (sites) with their own data and settings.


  ## Relationship Between Apps and Sites

  When you install an app using Bench, a specific version of the app becomes globally available in your bench workspace. Every site created within that workspace will use that same version of the app, ensuring consistency across your projects.

  This approach simplifies maintenance since all sites share the common functionality and bug fixes provided by that version of the app. If an update or improvement is released, upgrading the app in the bench will automatically benefit every site that utilizes it.

  In summary, the version of an app is uniform for all sites in your bench, making it easier to manage development, troubleshooting, and enhancements across your Frappe environment.
  ![Frappe Sites and Application Conceptual diagram](./md_image_assets/frappe_sites_and_applications.png)



Key benefits include:
- **Ease of Use:** Provides a straightforward interface to execute common tasks.
- **Automation:** Automates repetitive setup and deployment tasks.
- **Consistency:** Ensures that your Frappe apps and their dependencies are organized in a standardized way.

Overall, Frappe Bench is essential for developers working with the Frappe framework, as it greatly enhances productivity and simplifies project management.
### Step 1: Install Bench CLI

We’ll use `pip` (Python’s package manager) to install it globally:

```bash
sudo pip3 install frappe-bench
```

> `Example`
```bash
└─$ sudo pip3 install frappe-bench
error: externally-managed-environment

× This environment is externally managed
╰─> To install Python packages system-wide, try apt install
    python3-xyz, where xyz is the package you are trying to
    install.
    
    If you wish to install a non-Kali-packaged Python package,
    create a virtual environment using python3 -m venv path/to/venv.
    Then use path/to/venv/bin/python and path/to/venv/bin/pip. Make
    sure you have pypy3-venv installed.
    
    If you wish to install a non-Kali-packaged Python application,
    it may be easiest to use pipx install xyz, which will manage a
    virtual environment for you. Make sure you have pipx installed.
    
    For more information, refer to the following:
    * https://www.kali.org/docs/general-use/python3-external-packages/
    * /usr/share/doc/python3.13/README.venv

note: If you believe this is a mistake, please contact your Python installation or OS distribution provider. You can override this, at the risk of breaking your Python installation or OS, by passing --break-system-packages.
hint: See PEP 668 for the detailed specification.
```

Ah! Kali Linux (and newer Debian/Ubuntu) enforces **PEP 668**, which prevents installing Python packages system-wide using `sudo pip3` to avoid breaking the OS. ⚠️

---

### **Use a Python Virtual Environment (recommended)**

1. Create a virtual environment:

```bash
python3 -m venv ~/frappe-bench-env
```
> `Example`
```bash
└─$ python3 -m venv frappe-bench-env 
```

2. Activate it:

```bash
source ~/frappe-bench-env/bin/activate
```
> `Example`
```bash
└─$ source frappe-bench-env/bin/activate
                                                                                                                                        
┌──(frappe-bench-env)─(ricksy㉿Ricksy)-[~/Documents/ZNG/FRAPPE]
└─$ 
```

3. Upgrade pip inside the venv:

```bash
pip install --upgrade pip
```
> `Example`
```bash
└─$ pip install --upgrade pip
Requirement already satisfied: pip in ./frappe-bench-env/lib/python3.13/site-packages (25.2)
```
`Keep In Mind!` Upgrading pip ensures you have the latest version, which includes improved dependency resolution, enhanced security, and bug fixes. This minimizes the chance of encountering issues during package installations in the virtual environment.

4. Install Frappe Bench inside the venv (no sudo needed):

```bash
pip install frappe-bench
```
> `Example`
```bash
└─$ pip install frappe-bench
Collecting frappe-bench
  Downloading frappe_bench-5.25.9-py3-none-any.whl.metadata (16 kB)
Collecting click~=8.2.0 (from frappe-bench)
  Downloading click-8.2.1-py3-none-any.whl.metadata (2.5 kB)
Collecting gitpython~=3.1.30 (from frappe-bench)
  Downloading gitpython-3.1.45-py3-none-any.whl.metadata (13 kB)
Collecting honcho (from frappe-bench)
  Downloading honcho-2.0.0-py3-none-any.whl.meta
```

5. Now you can run `bench --version` and all bench commands will use this environment.

Check installation:

```bash
bench --version
```

It should show something like `5.x.x` (the latest version).

---
```bash
└─$ bench --version
5.25.9
```

> To exit the venv later: `deactivate`

---


### Step 2: Create a new Bench

A “bench” is like a workspace that can contain multiple sites/apps.

```bash
bench init my-bench --frappe-branch version-14
```
OR
```bash
bench init my-bench --python /home/ricksy/.pyenv/versions/3.10.13/bin/python
```
OR 
```bash
bench init my-bench 
```


The command creates a new workspace (the bench) and sets it up with Frappe version 14. Here’s what happens:
  - **Workspace initialization**
    A folder called my-bench is created. This folder will contain [sites](#sites), [applications](#applications), and configuration files.
  - **Frappe Version**
    The flag `--frappe-branch version-14` tells Bench to clone the Frappe repository using the version-14 branch, ensuring you work with the stable version 14 of Frappe.
  - **Python Version**
    The `--python` flag specifies which Python interpreter to use when creating the new bench. This is important because Frappe Bench sets up a Python virtual environment; by using the flag, you ensure that the virtual environment is created with a specific version of Python (in this case, Python 3.10.13) rather than the system default. This can help avoid version conflicts and ensures consistency across development environments.
  - **Environment Setup** 
    Bench sets up a Python virtual environment, installs dependencies, clones the Frappe source, and prepares the folder structure so that you can start developing sites and apps.
  - **Without Flags `bench init my-bench`** Frappe Bench will use default settings. 
    - **Repository Branch**: It clones the default branch of the Frappe repository instead of a specified branch (like version-14).
    - **Python Interpreter**: It uses the system default Python interpreter to create the virtual environment.

#### `CAUTION`
Be running the above `bench init *` command, MariaDB (or MySQL) must be running because Frappe Bench requires a running database to initialize the bench environment.

Explanation:

* `my-bench` → the folder that will hold your sites and apps.

This will take a few minutes as it downloads Frappe and sets up the environment.

Once you are done the bench will have the following files and folder

```bash
└─$ ls -laFuh
total 36K
drwxrwxr-x 7 ricksy ricksy 4.0K Oct  1 11:23 ./
drwxrwxr-x 4 ricksy ricksy 4.0K Oct  1 11:22 ../
drwxrwxr-x 3 ricksy ricksy 4.0K Oct  1 11:24 apps/
drwxrwxr-x 3 ricksy ricksy 4.0K Oct  1 11:22 config/
drwxrwxr-x 6 ricksy ricksy 4.0K Oct  1 11:22 env/
drwxrwxr-x 2 ricksy ricksy 4.0K Oct  1 11:22 logs/
-rw-rw-r-- 1 ricksy ricksy  346 Oct  1 11:22 patches.txt
-rw-rw-r-- 1 ricksy ricksy  337 Oct  1 11:22 Procfile
drwxrwxr-x 3 ricksy ricksy 4.0K Oct  1 11:25 sites/
```
What to learn more about the bench structure [click here](./07_03_Frappe_Bench_File_Structure.md) 
---
#### Consider the following:

1. **Check Redis**: You might get a warning about Redis not being able to update the assets, ensure that Redis is running. You can start Redis with:

   ```bash
   sudo systemctl start redis-server
   ```

2. **Set Up a Site**: You can now set up your site. Run the following command to create a new site:

   ```bash
   bench new-site your-site-name
   ```

3. **Install Apps**: After setting up the site, install any additional apps you need:

   ```bash
   bench --site your-site-name install-app frappe
   ```

4. **Start the Bench**: Once the setup is complete, you can start the bench:

   ```bash
   bench start
   ```

This should start the Frappe development server. You should now be able to access the site by visiting `http://localhost:8000` in your browser.

### Step 3: Move into the Bench folder

```bash
cd my-bench
```

---

### Step 4: Create your first site

```bash
bench new-site site1.local
```

You’ll be prompted for:

* **MySQL root password** (the one you set for MariaDB).
* **Administrator password** (for logging into the Frappe app).

---

`Remember` 
Before creating a new site, you must be inside your bench workspace.
This is necessary because commands like `bench new-site site1.local` rely on the bench’s configuration and structure. If you try to run them from another directory, you may encounter errors.

### Step 5: Start the development server

```bash
bench start
```

* This will start Frappe’s web server at: `http://localhost:8000`
* Open it in your browser and log in with the admin password you set.

---

✅ Once this is done, we can move to **creating your first simple app** inside this bench.

### Example Bench Creation Output
```bash
┌──(frappe-bench-env)─(ricksy㉿Ricksy)-[~/Documents/FRAPPER_PROJECTS]
└─$ bench init my-bench 
Setting Up Environment
$ python3 -m venv env
$ /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/env/bin/python -m pip install --quiet --upgrade pip
$ /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/env/bin/python -m pip install --quiet wheel
Getting frappe
$ git clone https://github.com/frappe/frappe.git  --depth 1 --origin upstream
Cloning into 'frappe'...
remote: Enumerating objects: 3295, done.
remote: Counting objects: 100% (3295/3295), done.
remote: Compressing objects: 100% (2888/2888), done.
remote: Total 3295 (delta 435), reused 2244 (delta 316), pack-reused 0 (from 0)
Receiving objects: 100% (3295/3295), 16.42 MiB | 3.43 MiB/s, done.
Resolving deltas: 100% (435/435), done.
Installing frappe
$ /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/env/bin/python -m pip install --quiet --upgrade -e /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/apps/frappe 
$ yarn install --check-files
yarn install v1.22.22
[1/5] Validating package.json...
[2/5] Resolving packages...
[3/5] Fetching packages...
[4/5] Linking dependencies...
warning " > @frappe/esbuild-plugin-postcss2@0.1.3" has unmet peer dependency "less@^4.x".
warning " > @frappe/esbuild-plugin-postcss2@0.1.3" has unmet peer dependency "stylus@^0.x".
warning " > @vue/component-compiler@4.2.4" has unmet peer dependency "vue-template-compiler@*".
[5/5] Building fresh packages...
Done in 7.50s.
Found existing apps updating states...
$ bench build
Assets for Commit 5252d5ad478652d8b63ddf89d178c01252788cc0 don't exist
✔ Application Assets Linked                                                                                  ules     


yarn run v1.22.22
$ node esbuild --production --run-build-command
Browserslist: caniuse-lite is outdated. Please run:
  npx update-browserslist-db@latest
  Why you should do it regularly: https://github.com/browserslist/update-db#readme
File                                                        Size

frappe/dist/js/
├─ billing.bundle.QQE2RPCA.js                               4.44 Kb
├─ bootstrap-4-web.bundle.FOZOVELL.js                       1.73 Kb
├─ calendar.bundle.4A4YITIU.js                              264.60 Kb
├─ controls.bundle.KNDUJWFY.js                              885.76 Kb
├─ data_import_tools.bundle.44FYB4HH.js                     129.08 Kb
├─ desk.bundle.AZDKLNRT.js                                  1118.13 Kb
├─ dialog.bundle.RSZSA2ZU.js                                58.97 Kb
├─ form.bundle.34R7ABP4.js                                  171.96 Kb
├─ frappe-web.bundle.P3JJW43J.js                            834.16 Kb
├─ libs.bundle.TIV7ZGVY.js                                  556.25 Kb
├─ list.bundle.PTSJWA6V.js                                  209.91 Kb
├─ logtypes.bundle.5KO3ZOOI.js                              0.72 Kb
├─ onboarding_tours.bundle.RAUR6X4Z.js                      7.60 Kb
├─ photoswipe.bundle.YSXZQA64.js                            60.50 Kb
├─ report.bundle.LBCURU36.js                                207.70 Kb
├─ sentry.bundle.AX44GVWW.js                                74.42 Kb
├─ syntax_highlighting.bundle.YHGNRCUE.js                   38.95 Kb
├─ telemetry.bundle.LKEZCADB.js                             2.59 Kb
├─ video_player.bundle.DUYYLSFO.js                          120.67 Kb
├─ web_form.bundle.ZB7EFWVM.js                              1083.63 Kb
├─ form_builder.bundle.ZBLS2VFG.js                          800.31 Kb
├─ form_builder.bundle.NRO4L4TB.css                         23.14 Kb
├─ print_format_builder.bundle.STTGJGPR.js                  685.26 Kb
├─ print_format_builder.bundle.FOXRTQBT.css                 5.60 Kb
├─ workflow_builder.bundle.5S4MKBMX.js                      352.80 Kb
├─ workflow_builder.bundle.GP4YBVCW.css                     10.99 Kb
├─ build_events.bundle.YDNCRGU3.js                          105.71 Kb
├─ build_events.bundle.ZX53ULE4.css                         1.29 Kb
├─ file_uploader.bundle.GTF4OG42.js                         204.46 Kb
├─ file_uploader.bundle.MLANFDW4.css                        6.58 Kb
└─ kanban_board.bundle.F6FPXXED.js                          578.30 Kb

frappe/dist/css/
├─ desk.bundle.7ZEQDAVX.css                                 609.08 Kb
├─ email.bundle.GFDP3AGN.css                                5.97 Kb
├─ login.bundle.KU54SCGT.css                                32.64 Kb
├─ print.bundle.A6LNS3KW.css                                207.32 Kb
├─ print_format.bundle.KHEENHYA.css                         186.68 Kb
├─ report.bundle.SV7YUUO6.css                               5.53 Kb
├─ web_form.bundle.VH3VHGOW.css                             14.88 Kb
└─ website.bundle.S2H6QLZT.css                              453.65 Kb

frappe/dist/css-rtl/
├─ desk.bundle.LNGLHIIZ.css                                 609.59 Kb
├─ email.bundle.WK4KANPF.css                                5.98 Kb
├─ login.bundle.GKIBUXQU.css                                32.64 Kb
├─ print.bundle.MQJ2TZMD.css                                207.47 Kb
├─ print_format.bundle.T4PF7D3O.css                         186.80 Kb
├─ report.bundle.JGUXQ3TN.css                               5.52 Kb
├─ web_form.bundle.FZUWVCHC.css                             14.88 Kb
└─ website.bundle.IRNOJZ55.css                              453.82 Kb

 DONE  Total Build Time: 24.994s

 WARN  Cannot connect to redis_cache to update assets_json
 WARN  Cannot connect to redis_cache to update assets_json
 WARN  Cannot connect to redis_cache to update assets_json
Done in 26.36s.
Compiling translations for frappe
MO file created at /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/sites/assets/locale/it/LC_MESSAGES/frappe.mo
MO file created at /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/sites/assets/locale/tr/LC_MESSAGES/frappe.mo
MO file created at /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/sites/assets/locale/af/LC_MESSAGES/frappe.mo
MO file created at /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/sites/assets/locale/bs/LC_MESSAGES/frappe.mo
MO file created at /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/sites/assets/locale/cs/LC_MESSAGES/frappe.mo
MO file created at /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/sites/assets/locale/pt/LC_MESSAGES/frappe.mo
MO file created at /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/sites/assets/locale/ru/LC_MESSAGES/frappe.mo
MO file created at /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/sites/assets/locale/pt_BR/LC_MESSAGES/frappe.mo
MO file created at /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/sites/assets/locale/zh/LC_MESSAGES/frappe.mo
MO file created at /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/sites/assets/locale/eo/LC_MESSAGES/frappe.mo
MO file created at /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/sites/assets/locale/pl/LC_MESSAGES/frappe.mo
MO file created at /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/sites/assets/locale/nb/LC_MESSAGES/frappe.mo
MO file created at /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/sites/assets/locale/fi/LC_MESSAGES/frappe.mo
MO file created at /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/sites/assets/locale/da/LC_MESSAGES/frappe.mo
MO file created at /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/sites/assets/locale/de/LC_MESSAGES/frappe.mo
MO file created at /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/sites/assets/locale/vi/LC_MESSAGES/frappe.mo
MO file created at /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/sites/assets/locale/es/LC_MESSAGES/frappe.mo
MO file created at /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/sites/assets/locale/sr_CS/LC_MESSAGES/frappe.mo
MO file created at /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/sites/assets/locale/hu/LC_MESSAGES/frappe.mo
MO file created at /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/sites/assets/locale/hr/LC_MESSAGES/frappe.mo
MO file created at /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/sites/assets/locale/sr/LC_MESSAGES/frappe.mo
MO file created at /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/sites/assets/locale/ar/LC_MESSAGES/frappe.mo
MO file created at /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/sites/assets/locale/id/LC_MESSAGES/frappe.mo
MO file created at /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/sites/assets/locale/zh_TW/LC_MESSAGES/frappe.mo
MO file created at /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/sites/assets/locale/fr/LC_MESSAGES/frappe.mo
MO file created at /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/sites/assets/locale/nl/LC_MESSAGES/frappe.mo
MO file created at /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/sites/assets/locale/th/LC_MESSAGES/frappe.mo
MO file created at /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/sites/assets/locale/ta/LC_MESSAGES/frappe.mo
MO file created at /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/sites/assets/locale/fa/LC_MESSAGES/frappe.mo
MO file created at /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/sites/assets/locale/sv/LC_MESSAGES/frappe.mo
SUCCESS: Bench my-bench initialized
```
