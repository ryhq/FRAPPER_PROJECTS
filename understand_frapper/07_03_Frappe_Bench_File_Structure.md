
# Frappe Bench File Structure

This document explains the structure of files and directories inside a Frappe Bench environment.

### 1. `apps/`

* **Description**: This directory contains all the applications that are installed in the Bench.

  * This includes both core applications (like `frappe`) and custom applications created for the project.
  * Each app is stored in its own folder, and this folder contains the app's source code, configurations, and assets.
  * Example: If you install a new app like `erpnext`, it will reside here.

### 2. `config/`

* **Description**: Contains configuration files for the Bench instance.

  * `config/` typically holds various settings that influence how the Bench and its services operate.
  * Common configurations are related to environment settings, application settings, and paths for services like Redis, MariaDB, and others.
  * Example files you might find here include `sites/common_site_config.json` or `sites/{site_name}/site_config.json`.

### 3. `env/`

* **Description**: This is the Python virtual environment created when you initialize the Bench.

  * The virtual environment helps isolate the dependencies required for the Bench, Frappe, and all installed applications.
  * The Python environment is located here along with the installed Python packages.
  * All Python-related commands for this Bench instance should use this environment.
  * Inside this folder, you will find Python binaries, libraries, and the `lib` folder with the installed dependencies.

### 4. `logs/`

* **Description**: This directory holds log files.

  * These logs contain useful information for debugging, checking system behavior, and identifying errors.
  * Logs can be generated for various components such as Frappe, Redis, or MariaDB.

### 5. `patches.txt`

* **Description**: A file that records patches applied during the Bench setup.

  * These patches are updates or fixes applied to the Frappe framework or other applications.
  * The `patches.txt` file keeps track of which patches have been applied to ensure the system remains up-to-date.

    ```bash
    └─$ cat patches.txt                                                        
    bench.patches.v3.deprecate_old_config
    bench.patches.v3.celery_to_rq
    bench.patches.v3.redis_bind_ip
    bench.patches.v4.update_node
    bench.patches.v4.update_socketio
    bench.patches.v4.install_yarn #2
    bench.patches.v5.fix_user_permissions
    bench.patches.v5.fix_backup_cronjob
    bench.patches.v5.set_live_reload_config
    bench.patches.v5.update_archived_sites
    ```
### 6. `Procfile`

* **Description**: A file used for defining the processes for the application, especially when deploying to platforms like Heroku.

  * This file specifies which commands should be run to start various services such as `web`, `worker`, and `scheduler`.
  * Example content:

    ```
    web: bench start
    worker: bench worker
    redis: redis-server
    ```

### 7. `sites/`

* **Description**: This is where the actual Frappe sites are stored.

  * A "site" in Frappe refers to an instance of the application (for example, a customer-specific environment). Each site has its own database, configuration files, and assets.
  * Inside this directory, you'll find a folder for each created site (e.g., `your-site-name`).
  * Each site folder contains:

    * **`conf/`**: Configuration files for the site, including database settings.
    * **`logs/`**: Logs specific to the site.
    * **`private/`**: Files uploaded or stored privately for the site.
    * **`public/`**: Public files accessible from the web.
    * **`sites/{site_name}/apps/`**: Installed apps for that particular site.

---

### Example of the Directory Structure

```bash
└── my-bench/
    ├── apps/                # Contains all apps (frappe, erpnext, custom apps, etc.)
    ├── config/              # Configuration files for Bench environment
    ├── env/                 # Virtual environment for Python dependencies
    ├── logs/                # Log files related to Bench activities
    ├── patches.txt          # Records applied patches during setup
    ├── Procfile             # Specifies the processes to be run (e.g., web, worker)
    └── sites/               # Sites created within the Bench (each site is like a separate Frappe instance)
```

---

This structure is crucial for organizing and managing your Frappe Bench instance. Each folder and file plays an essential role in the operation, configuration, and management of the environment and its applications.

---