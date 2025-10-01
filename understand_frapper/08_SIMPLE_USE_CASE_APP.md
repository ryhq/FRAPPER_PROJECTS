# CREATING A SIMPLE FRAPPE SITE OR APP

This use case showcase how to create a new frappe site or call is an app
# Table of Contents

1. [Creating a Simple Frappe Site or App](#creating-a-simple-frappe-site-or-app)
2. [01. Configure MariaDB Password](#01-configure-mariadb-password)
   - [Login to MariaDB as root](#1-login-to-mariadb-as-root)
   - [Create a new database user](#2-create-a-new-database-user)
   - [Grant privileges](#3-grant-privileges-so-frappe-can-createmanage-sites)
   - [Apply changes](#4-apply-changes)
   - [Exit MariaDB](#5-exit-mariadb)
   - [Security Considerations](#security-concern)
3. [02. Create a New Frappe Site](#02-create-a-new-frappe-site)
   - [Full Command Template](#full-command-template)
   - [Explanation of Flags](#explanation-of-each-flag-)
   - [Example](#example)
   - [Root Credentials vs Custom DB User](#question)
   - [Using Own DB User Without Root](#case-2-use-your-own-db-user-no-root)
   - [Tips for Custom DB Names](#tip)
4. [Actual Implementation](#actual-implementation)
   - [Login to MariaDB](#01-login)
   - [Create Frappe User](#02-create-frappe-user)
   - [Create New Database](#03-create-new-database)
   - [Grant Privileges](#04-grant-all-privileges-for-database-pocket_ledger-to-frappeuser)
   - [Apply Changes](#05-apply-changes)
   - [Create Frappe Site](#05-creating-frappe-site)
5. [Dropping a Frappe Site](#06-droping-site)
   - [Stop the Bench](#1-stop-the-bench-optional)
   - [Drop the Site](#06-droping-site)

## 01. CONFIGURE MARIADB PASSWORD
Frapper requires a user (or default `root` user) with password set in MariaDB, you will need to setup `root` user password or create a new user with password and use that user to create frappe app. If you forgot the **root password**, we can reset it by starting MariaDB in safe mode (`--skip-grant-tables`) and updating it manually.

Actually it is recommended to create a user for frappe projects, instead of using `root`. Here’s how you can create a dedicated MariaDB user for your Frappe projects:-

---

### 1. Login to MariaDB as root

```bash
sudo mariadb -u root -p
```
---

### 2. Create a new database user (replace `frappeuser` and `frappe_password`)

```sql
CREATE USER 'frappeuser'@'localhost' IDENTIFIED BY 'frappe_password';
```

---

### 3. Grant privileges so Frappe can create/manage sites

```sql
GRANT ALL PRIVILEGES ON *.* TO 'frappeuser'@'localhost' WITH GRANT OPTION;
```

---

### 4. Apply changes

```sql
FLUSH PRIVILEGES;
```

---

### 5. Exit MariaDB

```sql
EXIT;
```

---

Now your new user is:

* **Username:** `frappeuser`
* **Password:** `frappe_password`

When you run Frappe commands like creating a new site:

```bash
bench new-site mysite.localhost --mariadb-root-username frappeuser --mariadb-root-password frappe_password
```

### SECURITY CONCERN
Do not grant all privileges to new frapper user instead just some. — it’s always better to **restrict database privileges** for security. Instead of giving your `frappeuser` full access to everything, we’ll only allow it to manage the databases it needs for Frappe.

---

### 1. Login as root

```bash
sudo mariadb -u root -p
```

---

### 2. Create the user

```sql
CREATE USER 'frappeuser'@'localhost' IDENTIFIED BY 'frappe_password';
```

---

### 3. Grant limited privileges

Frappe creates and manages its own databases when you make new sites. So you should grant privileges only on databases **starting with `site%`** (or `frappe%`, depending on your naming). Example:

```sql
GRANT ALL PRIVILEGES ON `site%`.* TO 'frappeuser'@'localhost';
```

If you don’t want Frappe to create databases, you can **pre-create them manually** and then only grant privileges on those databases:

```sql
CREATE DATABASE mysite;
GRANT ALL PRIVILEGES ON mysite.* TO 'frappeuser'@'localhost';
```

---

### 4. Apply changes

```sql
FLUSH PRIVILEGES;
```

---

### 5. Exit

```sql
EXIT;
```

---

Now your user can only manage the databases relevant to Frappe.
When creating a new site, just pass the credentials:

```bash
bench new-site mysite.localhost --db-name mysite --db-host localhost --mariadb-root-username frappeuser --mariadb-root-password frappe_password
```

---
#### `TIP` 
Frappe auto-generates a random DB name like `_3378d337450b6bf1` for the new site. But if you want **control over the DB name**, you can explicitly pass it with the `--db-name` flag, like this:
```bash
bench new-site site1.local --db-name site1_db
```

That way, instead of `_3378d337450b6bf1`, your site will use a clean and predictable database name (`site1_db`).

👉 This is especially useful when:

* You want easier database management (backups, restores).
* You run multiple Frappe sites on the same MariaDB instance.
* You’re debugging directly inside MariaDB.


## 02. CREATE A NEW FRAPPE SITE

After configuring MariaDB, create a new Frappe site with the bench tool. Here’s a **full command template** you can use to create a new Frappe site with a **custom database name** and other useful flags:

```bash
bench new-site <site-name.local> \
  --mariadb-root-username root \
  --mariadb-root-password <ROOT_DB_PASSWORD> \
  --db-name <custom_db_name> \
  --db-user <frappe_db_user> \
  --db-password <frappe_db_password> \
  --admin-password <frappe_admin_password> \
  --no-mariadb-socket
```

---

### Explanation of each flag 🔑

* **`<site-name.local>`** → The name of your site (e.g., `erp.local` or `mysite.local`).
* **`--mariadb-root-username root`** → Root user of your MariaDB server.
* **`--mariadb-root-password <ROOT_DB_PASSWORD>`** → Root password of MariaDB.
* **`--db-name <custom_db_name>`** → The database name you want (instead of a random hash). Example: `frappe_site1_db`.
* **`--db-user <frappe_db_user>`** → Custom DB user for this site. Example: `frappe_user`.
* **`--db-password <frappe_db_password>`** → Password for that DB user.
* **`--admin-password <frappe_admin_password>`** → Admin password for logging into the new site (default ERPNext/Frappe Administrator).
* **`--no-mariadb-socket`** → Ensures TCP is used instead of socket (important on some Linux distros where socket file causes connection errors).

---

### Example:

```bash
bench new-site erp.local \
  --mariadb-root-username root \
  --mariadb-root-password root123 \
  --db-name erp_db \
  --db-user frappeuser \
  --db-password frappe123 \
  --admin-password admin123 \
  --no-mariadb-socket
```

This will create:

* Site: **erp.local**
* Database: **erp_db**
* DB User: **frappeuser** (with password `frappe123`)
* Site Admin login: **Administrator / admin123**

---

### QUESTION
```bash
--mariadb-root-username root \
--mariadb-root-password <ROOT_DB_PASSWORD> \

Is the above necessary, like is it a must. If we know the other user and password why specify the roots credentials
```
### ANSWER
No — **you don’t always need to pass the MariaDB root credentials** if:

* You **already created a MariaDB user** (e.g., `frappeuser`) with the right privileges (CREATE, DROP, ALTER, etc.) on the database.
* You **manually create the database** first, then just tell `bench new-site` which user/password to use.

---

### Case 1: Use Root (Default)

* If you don’t provide `--db-user` / `--db-password`, Bench will connect as root and create a new DB + DB user automatically.
* In that case, you **must** give root username and password.

---

### Case 2: Use Your Own DB User (No Root Needed)

If you’ve already created your own database and user, you can skip root flags:

```bash
bench new-site erp.local \
  --db-name erp_db \
  --db-user frappeuser \
  --db-password frappe123 \
  --admin-password admin123 \
  --no-mariadb-socket
```

Here, Bench won’t try to use `root`. It will just use the DB and user you gave.

---

🔑 **Important:**

* That user (`frappeuser`) must already have privileges on `erp_db`:

  ```sql
  CREATE DATABASE erp_db;
  CREATE USER 'frappeuser'@'localhost' IDENTIFIED BY 'frappe123';
  GRANT ALL PRIVILEGES ON erp_db.* TO 'frappeuser'@'localhost';
  FLUSH PRIVILEGES;
  ```

---

👉 So to answer your question:

* If you want Frappe/Bench to manage DB + user creation → you **must** give root.
* If you want full manual control and already prepared DB + user → you **don’t need root**, just pass `--db-name`, `--db-user`, `--db-password`.

---

⚡ Pro Tip: After creating the site, you can enable it in your `Procfile` by running:

```bash
bench use erp.local
```

---

Ensure your bench environment is correctly set up before executing the command.



### ACTUAL IMPLEMENTATION
#### 01. LOGIN
```bash
└─$ sudo mariadb -u root -p
[sudo] password for ricksy: 
Enter password: 
Welcome to the MariaDB monitor.  Commands end with ; or \g.
Your MariaDB connection id is 42
Server version: 11.8.3-MariaDB-1+b1 from Debian -- Please help get to 10k stars at https://github.com/MariaDB/Server

Copyright (c) 2000, 2018, Oracle, MariaDB Corporation Ab and others.

Type 'help;' or '\h' for help. Type '\c' to clear the current input statement.

MariaDB [(none)]> 
```
#### 02. CREATE FRAPPE USER
```bash
MariaDB [(none)]> CREATE USER 'frappeuser'@'localhost' IDENTIFIED BY 'hidden';
Query OK, 0 rows affected (0.009 sec)
```

#### 03. CREATE NEW DATABASE
```bash
MariaDB [(none)]> CREATE DATABASE pocket_ledger;
Query OK, 1 row affected (0.001 sec)
```

#### 04. GRANT ALL PRIVILEGES FOR DATABASE `pocket_ledger` TO `frappeuser`
```bash
MariaDB [(none)]> GRANT ALL PRIVILEGES ON pocket_ledger.* TO 'frappeuser'@'localhost';
Query OK, 0 rows affected (0.009 sec)
```

#### 05. APPLY CHANGES

```bash
FLUSH PRIVILEGES;
```

Going back to the bench

#### 05. CREATING FRAPPE SITE

```bash
└─$ bench new-site pocketledger.local \ 
  --mariadb-root-username root \
  --mariadb-root-password "" \
  --db-name pocket_ledger \
  --db-user frappeuser \
  --db-password Rick4450 \
  --admin-password admin \
  --force
MySQL root password: 

Installing frappe...
Updating DocTypes for frappe        : [========================================] 100%
Updating Dashboard for frappe
pocketledger.local: SystemSettings.enable_scheduler is UNSET
*** Scheduler is disabled ***                                           
```
`NOTE` Used `--force` because the database pocket_ledger already exists in MariaDB.
⚠️ `Reminder`: using --force will delete all data in that database.

#### 06. DROPING SITE
To delete a Frappe site safely, you can use the `bench drop-site` command. This removes the site from your bench and deletes its database. Here’s how:

1. **Stop the bench** (optional but recommended if the site is running):

```bash
bench stop
```

2. **Drop the site**:

```bash
bench drop-site pocketledger.local
```

This will:

* Delete the site from `sites/` folder.
* Drop its MariaDB database. This action removes all data, tables, and schema.
* Removes the database user (if created specifically for this site) else removes the privileges assign to the user on the database.
* Remove all related files for that site.

After this, you can safely create a new site with the same name.
```bash
└─$ bench drop-site pocketledger.local      
Taking backup of pocketledger.local
set -o pipefail; /usr/bin/mariadb-dump --user=frappeuser --host=127.0.0.1 --port=3306 --password=********** --single-transaction --quick --lock-tables=false pocket_ledger | /usr/bin/gzip >> ./pocketledger.local/private/backups/20251001_155141-pocketledger_local-database.sql.gz

Backup Summary for pocketledger.local at 2025-10-01 15:51:42.322940
Config  : /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/sites/pocketledger.local/private/backups/20251001_155141-pocketledger_local-site_config_backup.json 108.0B
Database: /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/sites/pocketledger.local/private/backups/20251001_155141-pocketledger_local-database.sql.gz 224.3KiB
Public  : /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/sites/pocketledger.local/private/backups/20251001_155141-pocketledger_local-files.tar 10.0KiB
Private : /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/sites/pocketledger.local/private/backups/20251001_155141-pocketledger_local-private-files.tar 10.0KiB
Dropping site database and user
Enter mysql super user [root]: root
MySQL root password: 
Moving site to archive under /home/ricksy/Documents/FRAPPER_PROJECTS/my-bench/archived/sites
```
From the above That means the site `pocketledger.local` was successfully backed up and removed. Frappe has:

* Created a backup of the database, config, public, and private files.
* Dropped the database and the MariaDB user associated with the site.
* Moved the site folder to `archived/sites/`.

#### 07. RUN THE SITE

Now your bench is clean, and you can safely create a new site with the same name or a different one.

You already have your Frappe site created (`pocketledger.local`), so now you just need to **serve it** and **map a local domain** to test it in your browser. Here's a step-by-step guide:

---

## 1. Start the Bench

From your bench folder:

```bash
bench start
```

This will start:

* `web` (Frappe web server)
* `worker` (background jobs)
* `scheduler` (for scheduled tasks)
* `redis` services (cache/queue)

By default, Frappe runs at:

```
http://127.0.0.1:8000
```

You can test it by visiting that URL in your browser.

---

## 2. Map a Local Domain

If you want to use `pocketledger.local` instead of `127.0.0.1:8000`, you need to edit your `/etc/hosts` file.

```bash
sudo nano /etc/hosts
```

Add this line:

```
127.0.0.1    pocketledger.local
```

Save and exit (`Ctrl+O`, `Enter`, `Ctrl+X`).

Now, your browser can resolve `pocketledger.local` to your local Frappe site.

## SIMPLY DO THIS
Run `bench --site <your site> add-to-hosts` in your bench directory and it will do the maping in step 2 all along

```bash
└─$ bench --site pocketledger.local add-to-hosts
[sudo] password for ricksy: 
127.0.0.1	pocketledger.local
::1	pocketledger.local
```
Then visit [http://pocketledger.local:8000/](http://pocketledger.local:8000/) and you see the login page

![Frappe Login Page](./md_image_assets/frappe_login.png)
---
## 3. Optional: Use Port 80 (HTTP) instead of 8000

By default, `bench start` uses **8000**, but if you want to access your site just by `http://pocketledger.local` (without port), you need **NGINX**:

1. Setup production environment:

```bash
bench setup production <your-system-user>
```

This does the following:

* Configures NGINX
* Sets up Supervisor to run Frappe in the background
* Enables Frappe to run on port 80

2. Restart services:

```bash
sudo systemctl restart nginx
sudo supervisorctl restart all
```

Then, you can just go to:

```
http://pocketledger.local
```

---

## 4. Summary

* **Development mode:** `bench start` → `http://127.0.0.1:8000`
* **Local domain mapping:** Edit `/etc/hosts` → `pocketledger.local`
* **Production mode (recommended for port 80):** `bench setup production <user>` → NGINX + Supervisor

---