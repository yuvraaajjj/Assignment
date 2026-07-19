# User Payout Management System

A simple backend system built using **FastAPI**, **SQLAlchemy**, and **SQLite** to manage affiliate user payouts.

This project was developed as part of an **SDE Intern Assignment**. The focus of the project is on implementing clean backend architecture and business logic rather than building a frontend.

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

The project uses SQLite.

## Users Table

Stores information about every user.

Fields

* id
* username
* withdrawable_balance
* last_withdrawal_at

---

## Sales Table

Stores all affiliate sales.

Fields

* id
* user_id
* brand
* earning
* status
* advance_paid
* advance_amount
* created_at

Possible Status

* pending
* approved
* rejected

---

## Advance Payouts Table

Stores every advance payout made.

Fields

* id
* sale_id
* amount
* status
* created_at

---

## Final Payouts Table

Stores final payout calculations after reconciliation.

Fields

* id
* sale_id
* user_id
* amount
* created_at

---

## Withdrawals Table

Stores withdrawal requests.

Fields

* id
* user_id
* amount
* status
* created_at

Possible Status

* pending
* success
* failed
* cancelled
* rejected

---

# API Endpoints

## Users

### Create User

POST

```
/users
```

Creates a new user.

---

### Get Users

GET

```
/users
```

Returns all users.

---

### Get User Balance

GET

```
/users/{user_id}/balance
```

Returns the user's current withdrawable balance.

---

## Sales

### Create Sale

POST

```
/sales
```

Creates a new sale.

Every new sale starts with **Pending** status.

---

### Get Sales

GET

```
/sales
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

### View Advance Payouts

GET

```
/payouts/advance
```

Returns all advance payout records.

---

### View Final Payouts

GET

```
/payouts/final
```

Returns all final payout records.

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
    "amount":50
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

### View Withdrawals

GET

```
/withdrawals
```

Returns all withdrawal records.

---

# Business Logic

## Advance Payout

Every pending sale receives an advance payout equal to **10%** of its earnings.

Example

Sale Earnings

```
₹100
```

Advance Paid

```
₹10
```

The sale is marked as:

```
advance_paid = True
```

This ensures that even if the advance payout API is called multiple times, the same sale will never receive another advance payout.

---

## Approved Sale

Example

Sale Earnings

```
₹100
```

Advance Already Paid

```
₹10
```

Remaining Payout

```
100 - 10 = ₹90
```

The remaining ₹90 is credited to the user's withdrawable balance.

---

## Rejected Sale

Example

Sale Earnings

```
₹100
```

Advance Already Paid

```
₹10
```

Since the sale was rejected, the user should not receive any payout.
The previously paid ₹10 is deducted from the user's withdrawable balance.

---

## Withdrawal Rule

A user can withdraw only once every 24 hours.
If another withdrawal is attempted before 24 hours have passed, the request is rejected.

---

## Failed Withdrawal Recovery

If a withdrawal fails after being created, the withdrawn amount is automatically credited back to the user's withdrawable balance.
