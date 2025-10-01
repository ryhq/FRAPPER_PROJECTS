# Install prerequisites (Python, Node.js, Redis, MariaDB/MySQL, Yarn) On Kali.
Kali is Debian-based, we can follow the Ubuntu/Debian setup steps. Let’s install everything one by one.

## Table of Contents

1. [Step 1: Update system](#step-1-update-system)
2. [Step 2: Install Python](#step-2-install-python)
3. [Step 3: Install Node.js](#step-3-install-nodejs)
4. [Step 4: Install Redis](#step-4-install-redis)
5. [Step 5: Install MariaDB (or MySQL, but MariaDB is preferred)](#step-5-install-mariadb-or-mysql-but-mariadb-is-preferred)
    1. [Using XAMPP's MySQL with Frappe Bench on Kali Linux](#using-xampps-mysql-with-frappe-bench-on-kali-linux)
    2. [Using newer system MariaDB alongside XAMPP For Debian/Kali](#using-newer-system-mariadb-alongside-xampp-for-debiankali)
6. [Step 6: Install Yarn (used for JS/CSS assets)](#step-6-install-yarn-used-for-jscss-assets)
    1. [Option 1: Use `npx` instead of `npm` with sudo](#option-1-use-npx-instead-of-npm-with-sudo)
    2. [Option 2: Use the full path to npm](#option-2-use-the-full-path-to-npm)
    3. [Option 3: Install Yarn via Debian repo (recommended for Linux)](#option-3-install-yarn-via-debian-repo-recommended-for-linux)


### Step 1: Update system

```bash
sudo apt update && sudo apt upgrade -y
```

> `Example`
```bash
└─$ sudo apt update && sudo apt upgrade -y
[sudo] password for ricksy: 
Hit:1 https://deb.nodesource.com/node_18.x nodistro InRelease                                                                          
Get:3 https://packages.microsoft.com/repos/code stable InRelease [3,590 B]                                                             
Get:4 https://packages.microsoft.com/repos/code stable/main amd64 Packages [20.0 kB]                  
Get:5 https://dl.google.com/linux/chrome/deb stable InRelease [1,825 B]                                                           
Get:2 http://kali.download/kali kali-rolling InRelease [34.0 kB] 
```

### Step 2: Install Python (Frappe v14+ needs Python 3.10+)

Check your version:

```bash
python3 --version
```

> `Example`
```bash 
└─$ python3 --version

Python 3.13.7
```

If it’s below 3.10, install:

```bash
sudo apt install python3.10 python3.10-dev python3-pip -y
```

### Step 3: Install Node.js (Frappe v14+ uses Node.js 16 or 18)

```bash
curl -fsSL https://deb.nodesource.com/setup_18.x | sudo -E bash -
sudo apt install -y nodejs
```

Check version:

```bash
node -v
npm -v
```

> `Example`
```bash 
└─$ node -v && npm -v
v20.17.0
11.1.0
```
### Step 4: Install Redis

```bash
sudo apt install redis-server -y
```


> `Example`
```bash
└─$ sudo apt install redis-server -y
redis-server is already the newest version (5:8.0.2-3).
redis-server set to manually installed.
```
Check status:

```bash
redis-server --version
```
> `Example`
```bash
└─$ redis-server --version
Redis server v=8.0.2 sha=00000000:0 malloc=jemalloc-5.3.0 bits=64 build=5a33a2b1553c5bfc
```

### Step 5: Install MariaDB (or MySQL, but MariaDB is preferred)

```bash
sudo apt install mariadb-server mariadb-client -y
```


Secure it:

```bash
sudo mysql_secure_installation
```

(Choose a root password when prompted, answer Y to most questions.)
#### Using XAMPP's MySQL with Frappe Bench on Kali Linux

If you already have XAMPP installed, it likely provides a MySQL server that you might use instead of installing MariaDB separately. Consider these steps:

1. Verify XAMPP services:
    ```bash
    sudo /opt/lampp/lampp status
    ```

    > `Example`
    ```bash
    └─$ sudo /opt/lampp/lampp status
    Version: XAMPP for Linux 8.2.12-0
    Apache is not running.
    MySQL is not running.
    ProFTPD is not running.

    ### RUNNING MY XAMPP

    └─$ sudo /opt/lampp/lampp start   
    Starting XAMPP for Linux 8.2.12-0...
    XAMPP: Starting Apache...ok.
    XAMPP: Starting MySQL...ok.
    XAMPP: Starting ProFTPD...ok.

    ### CHECKING THE STATUS
    └─$ sudo /opt/lampp/lampp status  
    Version: XAMPP for Linux 8.2.12-0
    Apache is running.
    MySQL is running.
    ProFTPD is running.
    ```
    `Remember` *This confirms that MySQL/MariaDB in running inside XAMPP*
2. Secure the MySQL instance using XAMPP’s configuration:
    ```bash
    sudo /opt/lampp/lampp security
    ```
    > `Example`
    ```bash
    └─$ sudo /opt/lampp/lampp security 

    XAMPP:  Quick security check...
    XAMPP:  MySQL is accessable via network. 
    XAMPP: Normaly that's not recommended. Do you want me to turn it off? [yes] 
    ```
3. Confirm that the MySQL version is compatible with Frappe’s requirements.
    ```bash
    sudo /opt/lampp/bin/mysql -V
    ```
    > `Example`
    ```bash
    └─$ sudo /opt/lampp/bin/mysql -V
    /opt/lampp/bin/mysql  Ver 15.1 Distrib 10.4.32-MariaDB, for Linux (x86_64) using readline 5.1
    ```

    `Remember` *Frappe works well with MariaDB 10.6 or MySQL 8.x*
4. Update your Frappe configuration with the correct MySQL (or MariaDB) connection details (host, port, username, and password).
5. If conflicts or version issues occur, consider installing a separate MariaDB server as per the standard instructions.
Frappe **expects MariaDB/MySQL to run as a system service** (not bundled inside XAMPP). While it *can* work with XAMPP, you’ll need to:

    * Always start MySQL with `sudo /opt/lampp/lampp start` before running Frappe.
    * Adjust the `my.cnf` file to match Frappe’s requirements (like enabling `innodb-file-format-barracuda`, etc.).

    👉 For a smooth setup, I recommend **installing MariaDB separately** (step 5), even if you already have XAMPP. That way, Frappe Bench integrates cleanly with the system database service.


#### Using newer **system MariaDB** alongside XAMPP For Debian/Kali
Install a newer **system MariaDB** alongside XAMPP For Debian/Kali
```bash
sudo apt install software-properties-common dirmngr -y
``` 
> `Example`
```bash
└─$ sudo apt install software-properties-common dirmngr -y
software-properties-common is already the newest version (0.99.30-4.1).
dirmngr is already the newest version (2.4.8-3).
dirmngr set to manually installed.
```
```bash
sudo add-apt-repository 'deb [arch=amd64] http://mirror.23media.com/mariadb/repo/10.6/debian bullseye main'
``` 
> `Example`
```bash
└─$ sudo add-apt-repository 'deb [arch=amd64] http://mirror.23media.com/mariadb/repo/10.6/debian bullseye main'
Repository: 'deb [arch=amd64] http://mirror.23media.com/mariadb/repo/10.6/debian bullseye main'
Description:
Archive for codename: bullseye components: main
```

**OR**
```bash
sudo apt install mariadb-server mariadb-client -y
```
> `Example`
```bash
sudo apt install mariadb-server mariadb-client -y
mariadb-server is already the newest version (1:11.8.3-1+b1).
mariadb-client is already the newest version (1:11.8.3-1+b1).
```

Then check:

```bash
mariadb --version
```

> `Example`
```bash
└─$ mariadb --version 

mariadb from 11.8.3-MariaDB, client 15.2 for debian-linux-gnu (x86_64) using  EditLine wrapper
```

---

⚠️ Important: This MariaDB will run on the default port `3306`. If XAMPP is also using port `3306`, you’ll have a conflict. In that case, either:

* Stop MySQL in XAMPP (so only system MariaDB runs), or
* Change ports so both can coexist.

#### Study the below
```bash
┌──(ricksy㉿Ricksy)-[~/Documents/FRAPPER PROJECTS]
└─$ sudo systemctl status mariadb
[sudo] password for ricksy: 
○ mariadb.service - MariaDB 11.8.3 database server
     Loaded: loaded (/usr/lib/systemd/system/mariadb.service; disabled; preset: disabled)
     Active: inactive (dead)
       Docs: man:mariadbd(8)
             https://mariadb.com/kb/en/library/systemd/
                                                                            ### MariaDB is initially inactive or dead                                          
┌──(ricksy㉿Ricksy)-[~/Documents/FRAPPER PROJECTS]
└─$ sudo systemctl start mariadb

Job for mariadb.service failed because the control process exited with error code.
See "systemctl status mariadb.service" and "journalctl -xeu mariadb.service" for details.
                                                                             ### Starting MariaDB service throwed an error because mysql is running on port 3306 same port which MariaDB wants to use. See the status below. You'll need to stop mysql server then start MariaDB.                                         
┌──(ricksy㉿Ricksy)-[~/Documents/FRAPPER PROJECTS]
└─$ sudo /opt/lampp/lampp status                                                
Version: XAMPP for Linux 8.2.12-0
Apache is running.
MySQL is running.
ProFTPD is running.
                                                                                                                      
┌──(ricksy㉿Ricksy)-[~/Documents/FRAPPER PROJECTS]
└─$ sudo /opt/lampp/lampp stop  
Stopping XAMPP for Linux 8.2.12-0...
XAMPP: Stopping Apache...ok.
XAMPP: Stopping MySQL...ok.
XAMPP: Stopping ProFTPD...ok.
                                                                                                                      
┌──(ricksy㉿Ricksy)-[~/Documents/FRAPPER PROJECTS]
└─$ sudo systemctl start mariadb

                                                                                                                      
┌──(ricksy㉿Ricksy)-[~/Documents/FRAPPER PROJECTS]
└─$ 

```

### Step 6: Install Yarn (used for JS/CSS assets)

```bash
sudo npm install -g yarn
```

> `Example`
```bash
└─$ sudo npm install -g yarn

sudo: npm: command not found
```
Ah, that’s a common little quirk on Linux 🐧

Even though `npm -v` works when you run it normally, sometimes **`sudo` can’t find npm** because the PATH for the root user doesn’t include npm’s location.

You have a few options:

---

#### **Option 1: Use `npx` instead of `npm` with sudo**

```bash
sudo npx yarn set version stable
```

---

#### **Option 2: Use the full path to npm**

Find where npm is installed:

```bash
which npm
```
It might show something like `/usr/bin/npm` or `/usr/local/bin/npm`.
> `Example`
```bash
└─$ which npm
/home/ricksy/.nvm/versions/node/v20.17.0/bin/npm
```

Then run:

```bash
sudo /usr/bin/npm install -g yarn
```

> `Example`
```bash
└─$ sudo /home/ricksy/.nvm/versions/node/v20.17.0/bin/npm install -g yarn

added 1 package in 5s
npm notice
npm notice New minor version of npm available! 11.1.0 -> 11.6.1
npm notice Changelog: https://github.com/npm/cli/releases/tag/v11.6.1
npm notice To update run: npm install -g npm@11.6.1
npm notice
```

You might then want to update

```bash
└─$ npm install -g npm@11.6.1

removed 25 packages, and changed 89 packages in 25s

28 packages are looking for funding
  run `npm fund` for details
```

---

#### **Option 3: Install Yarn via Debian repo (recommended for Linux)**

This avoids npm issues entirely:

```bash
curl -sS https://dl.yarnpkg.com/debian/pubkey.gpg | sudo apt-key add -
echo "deb https://dl.yarnpkg.com/debian/ stable main" | sudo tee /etc/apt/sources.list.d/yarn.list
sudo apt update
sudo apt install yarn -y
```

Check version:

```bash
yarn -v
```

---

💡 Personally, on Kali/Ubuntu, **Option 3 is cleanest** because it doesn’t rely on npm at all.

Do you want me to give you the **full commands for Option 3** to install Yarn now?

Check version:

```bash
yarn -v
```

> `Example`
```bash
└─$ yarn -v

1.22.22
```

---

👉 Once you’ve done these steps, we’ll move to [**installing Frappe Bench**](./07_02_Install_Frappe_Bench.md).