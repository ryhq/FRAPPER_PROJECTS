# High-Level Design: User Roles & Authentication

### Goal

I want **3 roles**:

* **Customer** → End-user who interacts with the app (e.g., booking, uploading details, etc.)
* **Worker** → Service provider who executes tasks, uploads updates, etc.
* **Admin** → Has full control: manage users, roles, permissions, dashboards. 

  **I need to remember:** In Frappe, the **Admin** role is built-in and automatically assigned to administrative users. I don't need to create it manually via the Role DocType.

The system must enforce **RBAC (Role-Based Access Control)**:

* Each **DocType** (like Booking, Car, Photos, etc.) will have specific permissions per role.
* Authentication is managed via **Frappe’s built-in user management**, with support for **session login, OAuth2, or API tokens**.

---

# Implementation Steps

## 1. **Define Roles**

* Go to **Role DocType** and create:

  * `Customer`
  * `Worker`

Each role is lightweight — just a label — until permissions are attached.

[Customer and Worker Role Creation Video](./assets/customer_and%20_worker_role_creation.mp4)
---

## 2. **Assign Roles to Users**

* Create users via **User DocType** (`Administrator > Users`).
* Assign one or more roles per user.

  * Example: A person may be both `Worker` and `Customer` if needed.
* Admin users get the `Admin` role by default.

[Assign Roles to Users Video](./assets/create_user_assign_roles.mp4)
---

## 3. **Role-Based Access Control (RBAC)**

Frappe manages permissions at the **DocType level**.

* Use **Role Permissions Manager** (`Settings > Role Permissions Manager`):

  * Example:

    * **Customer**: Can **Create** Bookings, **Read** their own Bookings, **Read/Upload** Photos.
    * **Worker**: Can **Read** assigned Bookings, **Update** booking status, **Upload** Photos.
    * **Admin**: Full CRUD access to all DocTypes, including system management.

---

## 4. **Authentication**

Out-of-the-box options:

1. **Session login** (standard username/password).
2. **API Authentication**:

   * Generate **API Key & Secret** for users (used in headers).
   * Supports **REST API** or **GraphQL** calls.
3. (Optional later) **OAuth2 / Social Logins** → Frappe has integrations.

---

## 5. **Admin Dashboard**

* Create a **Workspace (Desk Page)** for `Admin`:

  * Show KPIs (Bookings, Workers, Customers).
  * Quick links to manage Users, Roles, and DocTypes.
  * Charts or Reports via **Frappe Chart DocType**.

---

# Example Permission Matrix

| DocType     | Customer           | Worker                  | Admin       |
| ----------- | ------------------ | ----------------------- | ----------- |
| **Booking** | Create, Read (own) | Read, Update (assigned) | Full Access |
| **Car**     | Read (own)         | Read (assigned)         | Full Access |
| **Photos**  | Create (upload)    | Create, Read (assigned) | Full Access |
| **Users**   | –                  | –                       | Full Access |

---

👉 This structure will allow **scaling** later — if you add new DocTypes (e.g., Payments, Reports), you just extend the Role Permissions.

---

⚡ Next step:
Do you want me to write **exact Frappe commands / UI steps** to create the roles (`Customer`, `Worker`, `Admin`) and start setting up permissions in **Role Permissions Manager**?
