1. Feature List and Functionality

User Roles

· Roles: Customer, Worker, Admin
· Modules: Authentication module, Role-based access control (RBAC), Admin dashboard

Booking System

· Features: Book service by selecting car type, date/time, location. Display real-time availability. Optional add-ons.
· Modules: Booking management module, Calendar/availability system, Price calculator module
· Integration APIs: Google Maps API, Twilio API, SendGrid or Mailgun API

Before & After Photos

· Feature: Workers can upload “before” and “after” photos.
· Modules: File upload module, Cloud storage (AWS S3, Google Cloud Storage, or Firebase Storage), Admin approval system

Receipt Generation (via Dinero)

· Integration: Dinero API -> Automatically generate and send invoices after booking completion.
· Modules: Payment confirmation trigger -> Invoice generation -> Email receipt, Webhook listener for payment status

Pricing

· Features: Display transparent pricing by car size and service category. Optional add-ons with dynamic pricing.
· Modules: Pricing table system, Coupon or discount code system

Communication

· Integrations: Twilio API (SMS), Email API (SendGrid/Mailgun), Click-to-Call button not yet ready 

2. Design and UI/UX

Wireframes / Mockups
We'll design pages for: Homepage, Booking page, Customer dashboard, Worker dashboard, Manager Dashboard, Admin dashboard

Branding

· Logo & Colors: EcoSteam logo (green + blue, eco-clean vibe). Colors: #3CB043 (eco-green), #005B96 (deep blue), white background.
· Font: Poppins or Lato

3. Technical Specifications

Tech Stack

· Frontend: ERP
· Backend: ERP
· Database: ERP
· Storage: ERP
· Hosting: Digital Ocean

APIs & Integrations

· Dinero API: Generate/send receipts
· Twilio API: SMS confirmations & updates
· SendGrid/Mailgun API: Email confirmations & transactional emails
· Google Maps API: Address autocomplete & optional distance pricing
LTE simcard gps tracker and their mapping interface inside our ERP
· Sumup and Friisbi API: Payments & secure webhooks

Database Schema (simplified)

· Tables: users, cars, bookings, services, photos, payments, invoices

4. Content and Copy

· Homepage text, Service descriptions, FAQ section, Policy pages

5. Additional Features / Unique Selling Points

· EcoSteam App, Loyalty Points System, AI-powered photo verification, Carbon Offset Tracker

Summary: APIs and Modules to Use

· Payments: SumUp + Friisbi API -> Payment & webhook module
· Invoicing: Dinero API -> Invoice generator module
· SMS: Twilio API -> Booking notification module
· Email: SendGrid/Mailgun API -> Email notification module
· Mapping: Google Maps API -> Address + service area module
· File Uploads: AWS S3 -> Photo upload module