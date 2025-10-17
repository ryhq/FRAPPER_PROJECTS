# Frappe CRM Setup Steps

This document summarizes all the steps taken to set up Frappe CRM using ERPNext.

---

## 1. Check Frappe Version

```bash
cd ~/Documents/FRAPPER_PROJECTS/my-bench
bench version
```

Output indicated:
```
frappe 15.x.x-develop develop (5252d5a)
```

---

## 2. Install ERPNext App (Initial Attempt)

```bash
bench get-app erpnext --branch version-15
bench --site ecosteam.local install-app erpnext
```

**Notes:**
- Encountered version mismatch warning because Frappe v16-dev was installed.
- Dependencies conflicts were observed (pycountry, requests-oauthlib).

---

## 3. Remove Old ERPNext Installation

```bash
# Uninstall ERPNext from the site
bench --site ecosteam.local uninstall-app erpnext

# Remove ERPNext app folder
rm -rf apps/erpnext
```

---

## 4. Install ERPNext Compatible with Frappe v16

```bash
# Clone ERPNext v16 (development branch)
bench get-app erpnext --branch develop

# Install ERPNext on the site
bench --site ecosteam.local install-app erpnext
```

---

## 5. Build Assets and Migrate

```bash
bench build
bench --site ecosteam.local migrate
```

---

## 6. Access CRM Module

- Log in to your Frappe site.
- CRM module includes: **Leads, Opportunities, Customers, Contacts**.
- Example URL to access Leads:
```
http://ecosteam.local/desk#List/Lead/List
```

---

## Notes
- Frappe v16-dev is compatible with ERPNext v16.
- Using ERPNext v15 with Frappe v16-dev can cause runtime errors.
- Always ensure Frappe and ERPNext versions are compatible before installing apps.