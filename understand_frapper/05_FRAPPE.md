# Frappe
### **What is Frappe Framework?**

The **Frappe Framework** is a full-stack web application framework primarily used for building business applications. It powers **ERPNext**, which is an open-source ERP system, and is also used to build various other types of business applications. The framework is designed to simplify the development process by providing a set of tools and libraries that cover most of the typical needs of a modern web application: from the database layer to the user interface.

At its core, Frappe is designed to be flexible, modular, and scalable, making it suitable for both small-scale applications and large enterprise systems.

### **Key Features of Frappe Framework:**

1. **Full-Stack Framework**:

   * Frappe is a **full-stack framework**, meaning it handles both **backend** (server-side logic, databases) and **frontend** (user interface, web pages).

2. **Modular Design**:

   * The framework is designed around **modules** and **apps**, so you can easily create or extend applications with reusable components.
   * **ERPNext**, for example, is built as a module in the Frappe framework.

3. **Built-in Web Server**:

   * Frappe comes with its own lightweight **web server** that you can use to run your application directly, so you don’t need to configure external servers like Apache or Nginx for local development (although you can use them in production).

4. **Automatic UI Generation**:

   * One of the standout features of Frappe is its **auto-generated user interface (UI)**. When you define a document type (model) in the backend, Frappe automatically generates the UI for it.
   * This means that creating forms, lists, and dashboards is significantly easier.

5. **Database Abstraction**:

   * Frappe uses **MariaDB/MySQL** as the database backend and provides an abstraction layer to interact with the database.
   * The **DocType** model in Frappe defines the structure of the database table, but you don’t have to manually write SQL for basic CRUD (Create, Read, Update, Delete) operations.

6. **REST API**:

   * Frappe offers an **easy-to-use REST API** out of the box, which makes it easy to integrate your Frappe applications with other systems and services.

7. **Real-time WebSocket Communication**:

   * Frappe supports **WebSockets**, enabling real-time communication between the server and clients, which is useful for applications that need to update data in real-time (e.g., collaborative applications).

8. **Built-in Role and Permission System**:

   * Frappe includes a **role-based access control (RBAC)** system, allowing you to define roles and set permissions for different users and user groups in the application.

9. **Multi-tenancy**:

   * Frappe supports **multi-tenancy**, meaning you can host multiple instances (tenants) of an application from a single Frappe installation. Each tenant has its own separate database, while sharing common code.

   ![Frappe multi-tenancy conceptual diagram](./md_image_assets/frappe_multi_tenancy_conceptual_diagram.png)

### **Programming Languages Used to Create Frappe Framework**:

Frappe is built using a combination of the following technologies:

1. **Python**:

   * **Backend Development**: Frappe is primarily built using **Python**, which handles the server-side logic, API requests, and database interactions.
   * **Business Logic**: The business logic in Frappe (like workflows, validation, custom scripting) is written in Python. This makes Frappe a Python-based web framework, which is ideal for developers who are familiar with Python.
   * **Frappe's ORM (Object-Relational Mapping)**: The database interactions are handled through Python's ORM, making it easier to query and manipulate data.

2. **JavaScript (and jQuery)**:

   * **Frontend Development**: On the client side, Frappe uses **JavaScript** for dynamic UI components. Frappe provides an intuitive and interactive user interface, with the help of **jQuery** and some native JavaScript.
   * **Templates and Views**: Frappe uses **Jinja templating engine** to dynamically render HTML from Python views. This helps generate pages and forms that are rendered in the browser.

3. **HTML/CSS**:

   * The frontend is built using **HTML** and **CSS** for page layouts and styling.
   * Frappe has a consistent design system that allows you to create clean, responsive, and user-friendly UIs.

4. **MariaDB (MySQL)**:

   * The database is **MariaDB** (a MySQL fork) for storing data. It’s a relational database, and Frappe interacts with it using its ORM layer.

5. **Jinja (for Templating)**:

   * Frappe uses the **Jinja** templating engine for rendering dynamic HTML pages and templates.

   ![Frappe arichitecture](./md_image_assets/frappe_architecture.png)

### **Batteries Included**:

The phrase **“batteries included”** means that Frappe provides a comprehensive set of built-in features, reducing the need to integrate many external libraries or tools. Essentially, it comes with a lot of functionality out of the box, so developers don’t have to reinvent the wheel.

#### Some of the “batteries” included in Frappe are:

1. **Authentication & User Management**:

   * Frappe has built-in support for managing users, roles, and permissions. You can easily define who can access what parts of your application.

2. **Database Models (DocTypes)**:

   * Frappe's **DocType** system allows you to define models (data structures) that automatically generate the required database tables, forms, and list views.

3. **CRUD Operations**:

   * Frappe automatically handles **Create, Read, Update, Delete** operations on DocTypes, so developers don't need to manually write SQL queries for them.

4. **Automated User Interface**:

   * Once a **DocType** is defined in the backend, the system auto-generates the user interface (UI). Forms, lists, filters, and dashboards are created automatically.

5. **Built-in REST API**:

   * Frappe exposes a **REST API** automatically for every DocType, allowing you to easily interact with the data from external systems or front-end JavaScript applications.

6. **Reporting and Analytics**:

   * Frappe comes with a **reporting engine** for building custom reports and dashboards. These reports can be based on any DocType or custom query.

7. **Job Scheduling**:

   * Frappe includes a **scheduler** to automate tasks like background jobs, periodic checks, and batch updates.

8. **WebSockets**:

   * Real-time updates are available out of the box using **WebSockets**, allowing your applications to push updates to the user interface in real time.

9. **Multi-tenant Architecture**:

   * Frappe allows you to host multiple independent applications (tenants) within a single instance, sharing the same codebase but with separate databases.

10. **Custom Scripts & Workflows**:

    * You can create **custom scripts** to handle business logic, validation, and automated workflows. This is particularly useful for customizing the behavior of the application without needing to modify the core framework.

### **What Makes Frappe Unique?**

1. **Rapid Development**: With **auto-generated UI**, **models (DocTypes)**, and **built-in APIs**, Frappe significantly speeds up application development, especially for business applications.

2. **Modular and Extensible**: The modularity of Frappe allows you to easily add new apps or extend existing ones. If you need custom functionality, you can either extend existing modules or build your own.

3. **Scalability**: Frappe is designed to scale. Whether you’re running a small business app or a large enterprise solution (like ERPNext), Frappe can handle increased traffic and complexity.

4. **Focus on Business Needs**: Frappe is tailored for building business applications, and it comes with a lot of features out of the box that businesses need, such as role-based access control, accounting, inventory management, and more.

5. **Open Source**: As an open-source framework, Frappe allows you to customize and extend the code to suit your specific needs without being tied to proprietary software.

---

### **In Summary:**

The **Frappe Framework** is a **Python-based full-stack framework** that simplifies building complex web applications, especially business solutions like ERP systems. It includes built-in modules for **authentication**, **database models**, **CRUD operations**, **real-time communication**, and much more, making it a **“batteries included”** framework. It is designed to handle everything from the backend to the frontend, providing developers with powerful tools to quickly develop and deploy applications.