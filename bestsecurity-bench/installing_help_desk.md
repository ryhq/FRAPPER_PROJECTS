# Installing Frappe Helpdesk App on `bestsecurity.local`

This guide explains how to install the **Frappe Helpdesk app** on your newly created Frappe site `bestsecurity.local`.

---

## 1. Prerequisites

- I already have a Frappe bench setup with Python environment activated.
- The site `bestsecurity.local` is up and running.
- My bench directory is `~/Documents/FRAPPER_PROJECTS/bestsecurity-bench`.

---

## 2. Activate My Bench Environment

```bash
cd ~/Documents/FRAPPER_PROJECTS/bestsecurity-bench
source ./env/bin/activate
```
This ensures Python and Frappe commands run in the correct virtual environment.

## 3. GET `Helpdesk`

```bash
┌──(frappe-bench-env-bestsecurity)─(ricksy㉿Ricksy)-[~/Documents/FRAPPER_PROJECTS/bestsecurity-bench]
└─$ bench get-app helpdesk --branch main
```

## 4. GET `TELEPHONY` APP
Required before installing Helpdesk in site
```bash
┌──(frappe-bench-env-bestsecurity)─(ricksy㉿Ricksy)-[~/Documents/FRAPPER_PROJECTS/bestsecurity-bench]
└─$ bench get-app telephony https://github.com/frappe/telephony.git
Getting telephony
$ git clone https://github.com/frappe/telephony.git  --depth 1 --origin upstream
Cloning into 'telephony'...
remote: Enumerating objects: 63, done.
remote: Counting objects: 100% (63/63), done.
remote: Compressing objects: 100% (52/52), done.
remote: Total 63 (delta 11), reused 27 (delta 3), pack-reused 0 (from 0)
Receiving objects: 100% (63/63), 39.21 KiB | 154.00 KiB/s, done.
Resolving deltas: 100% (11/11), done.
Ignoring dependencies of https://github.com/frappe/telephony.git. To install dependencies use --resolve-deps
Installing telephony
$ /home/ricksy/Documents/FRAPPER_PROJECTS/bestsecurity-bench/env/bin/python -m pip install --quiet --upgrade -e /home/ricksy/Documents/FRAPPER_PROJECTS/bestsecurity-bench/apps/telephony 
$ bench build --app telephony
✔ Application Assets Linked                                                                                                                                                                                                                   


yarn run v1.22.22
$ node esbuild --production --apps telephony --run-build-command
File                                                        Size

 DONE  Total Build Time: 251.145ms

 WARN  Cannot connect to redis_cache to update assets_json
 WARN  Cannot connect to redis_cache to update assets_json
 WARN  Cannot connect to redis_cache to update assets_json
Done in 1.70s.
Compiling translations for telephony
```

## 05. INSTALL `TELEPHONY`
```bash
┌──(frappe-bench-env-bestsecurity)─(ricksy㉿Ricksy)-[~/Documents/FRAPPER_PROJECTS/bestsecurity-bench]
└─$ bench --site bestsecurity.local install-app telephony

Installing telephony...
Updating DocTypes for telephony     : [========================================] 100%
Updating Dashboard for telephony
```

## 06. INSTALL `HELPDESK`
Before installing `help desk` be sure that the app the run for redis to be active else you get an error
```bash
┌──(frappe-bench-env-bestsecurity)─(ricksy㉿Ricksy)-[~/Documents/FRAPPER_PROJECTS/bestsecurity-bench]
└─$ bench --site bestsecurity.local install-app helpdesk           
App telephony already installed

Installing helpdesk...
Updating DocTypes for helpdesk      : [========================================] 100%
```

