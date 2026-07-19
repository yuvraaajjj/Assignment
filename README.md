# User Payout Management System
---

# Tech Stack

* Python 3
* FastAPI
* SQLAlchemy ORM
* SQLite
* Uvicorn

---

# Features

### User Management

* Create users
* View all users
* Check a user's withdrawable balance

---

### Sales Management

* Create new sales
* Every sale is created with **Pending** status
* View all sales

---

### Advance Payout System

* Every pending sale is eligible for an advance payout.
* Advance payout is **10%** of the sale earnings.
* A sale receives an advance payout only once.
* Running the advance payout process multiple times does not create duplicate payouts.

---

### Sale Reconciliation

An administrator can reconcile a sale by marking it as:

* Approved
* Rejected

#### Approved Sale

The remaining payout is calculated as:

Remaining Payout = Sale Earnings − Advance Paid

The remaining amount is credited to the user's withdrawable balance.

#### Rejected Sale

If the sale is rejected, the user is not entitled to the advance amount.

The previously paid advance is deducted from the user's withdrawable balance.

---

### Withdrawal System

Users can withdraw money from their withdrawable balance.

Business Rules:

* A user can withdraw only if they have sufficient balance.
* Only one withdrawal is allowed every 24 hours.

---

### Failed Payout Recovery

If a withdrawal later becomes:

* Failed
* Cancelled
* Rejected

The withdrawn amount is automatically credited back to the user's withdrawable balance.

---

# Class Diagram

<img width="948" height="660" alt="image" src="https://github.com/user-attachments/assets/b4266dc1-5ba0-433d-ae2a-07e153786a4e" />

---

# Project Structure

```text
user-payout-system/

│
├── app/
│
├── database.py
├── models.py
├── schemas.py
├── config.py
├── main.py
│
├── routes/
│     ├── users.py
│     ├── sales.py
│     ├── payouts.py
│     └── withdrawals.py
│
├── services/
│     ├── user_service.py
│     ├── sale_service.py
│     ├── payout_service.py
│     └── withdrawal_service.py
│
├── requirements.txt
└── README.md
```

---

# Database Design

<img width="985" height="636" alt="image" src="https://github.com/user-attachments/assets/40cbc0c8-fa20-4155-b858-8d067625e9e4" />

---

# API Endpoints

## Users

### Create User

POST

```
/users
```

Request Body

```json
{
    "username": "Yuvraj"
}
```

Response Body

```json
    {
        "id": 1,
        "username": "Yuvraj",
        "withdrawable_balance": 0.0
    }
```
Creates a new user.

---
### Get Users

GET

```
/users
```

Response Body
```json
{
     {
        "id": 1,
        "username": "Yuvraj",
        "withdrawable_balance": 0.0
     }
}
```

Returns all users.

---

## Sales

### Create Sale

POST

```
/sales
```

Request Body

```json
{
  "user_id": 1,
  "brand": "brand_1",
  "earning": 40
}
```
Response Body

```json
[
    {
        "id": 1,
        "user_id": 1,
        "brand": "brand_1",
        "earning": 40.0,
        "status": "pending",
        "advance_paid": false,
        "advance_amount": 0.0
    }
}
```
Creates a new sale.
Every new sale starts with **Pending** status.

---

### Get Sales

GET

```
/sales
```

Response Body

```json
[
    {
        "id": 1,
        "user_id": 1,
        "brand": "brand_1",
        "earning": 40.0,
        "status": "pending",
        "advance_paid": false,
        "advance_amount": 0.0
    }
}
```
Returns all sales.

---

### Reconcile Sale

PATCH

```
/sales/{sale_id}/reconcile
```

Request Body

```json
{
    "status":"approved"
}
```

or

```json
{
    "status":"rejected"
}
```
Updates the sale status and performs the final payout calculation.

---

## Advance Payout

### Process Advance Payout

POST

```
/payouts/advance
```

Processes advance payouts for all eligible pending sales.
Only sales that have not already received an advance payout are processed.

---

## Withdrawals

### Withdraw Money

POST

```
/withdrawals
```

Request

```json
{
    "user_id":1,
}
```

Creates a withdrawal request.

---

### Update Withdrawal Status

PATCH

```
/withdrawals/{withdrawal_id}
```

Example

```json
{
    "status":"failed"
}
```

Updates the withdrawal status.
If the status becomes Failed, Cancelled or Rejected, the amount is refunded to the user.

---

# Design Decisions and Trade-offs

## 1. FastAPI for Backend Development

**Decision:**
FastAPI was chosen as the backend framework.

**Reason:**

* Easy to build REST APIs with minimal boilerplate.
* Clean dependency injection support.
* Good performance and modern Python features.

**Trade-off:**
For a larger production system, frameworks like Django could provide built-in authentication, admin panels, and ORM integration. However, FastAPI is lightweight and better suited for this assignment.

---

## 2. SQLite as the Database

**Decision:**
SQLite was used instead of PostgreSQL or MySQL.

**Reason:**

* No installation or configuration required.
* Easy to set up and run locally.
* Suitable for demonstrating database design and business logic.

**Trade-off:**
SQLite is not ideal for applications with many concurrent users because it has limited write concurrency. A production system would typically use PostgreSQL or MySQL.

---

## 3. SQLAlchemy ORM

**Decision:**
SQLAlchemy was used for database operations.

**Reason:**

* Provides an object-oriented way to interact with the database.
* Reduces raw SQL queries.
* Makes models and relationships easier to maintain.

**Trade-off:**
ORMs add a small performance overhead compared to raw SQL, but the improved readability and maintainability make them a better choice for this project.

---

## 4. Layered Architecture

**Decision:**
The application is divided into Routes, Services, and Database Models.

**Reason:**

* Routes handle HTTP requests and responses.
* Services contain the business logic.
* Models represent database tables.

This separation keeps the code organized and easier to maintain.

**Trade-off:**
A layered architecture requires more files compared to placing everything in one file, but it makes the project cleaner and easier to extend.

---

## 6. Idempotent Advance Payout Processing

**Decision:**
Each sale has an `advance_paid` flag.

**Reason:**
The advance payout process may run multiple times. The flag ensures that an advance payout is processed only once for each sale, preventing duplicate payments.

**Trade-off:**
This approach is simple and effective for a single application instance. In a distributed system, additional mechanisms such as database locks or distributed transactions would be required.

---

## 7. Withdrawal Restriction

**Decision:**
The user's last withdrawal timestamp is stored in the User table.

**Reason:**
Before processing a withdrawal, the system checks whether 24 hours have passed since the previous withdrawal.

**Trade-off:**
This implementation assumes a single application instance. In high-concurrency systems, stronger transaction handling would be required to prevent race conditions.

---

## 8. Failed Withdrawal Recovery

**Decision:**
If a withdrawal fails, the withdrawn amount is credited back to the user's withdrawable balance.

**Reason:**
This ensures users do not permanently lose funds because of failed payment processing.

**Trade-off:**
The recovery is performed immediately when the withdrawal status is updated. In a production environment, this would typically be handled asynchronously by a payment gateway callback or event-driven system.

---

If a withdrawal fails after being created, the withdrawn amount is automatically credited back to the user's withdrawable balance.
