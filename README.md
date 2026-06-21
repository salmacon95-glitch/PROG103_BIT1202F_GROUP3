# Clinic Queue Management System

## Overview

The Clinic Queue Management System is a healthcare management application designed to streamline patient registration, queue management, appointment scheduling, diagnosis tracking, healthcare worker management, pharmacy records, and payment processing.

The system consists of:

* A MySQL relational database for storing clinical data.
* A Python Tkinter desktop application for managing patient queues.
* A modern graphical user interface (GUI) for patient registration, search, and queue monitoring.

This project aims to improve healthcare service delivery by reducing patient waiting times and providing efficient management of clinic operations.

---

# Features

## Patient Management

* Register new patients
* Store patient personal information
* Maintain medical history records
* Search patient records

## Queue Management

* Add patients to waiting queue
* Prioritize emergency patients
* Process patients in queue order
* Monitor current queue status

## Appointment Management

* Schedule appointments
* Assign healthcare workers
* Track appointment dates and times

## Diagnosis & Treatment Management

* Record patient diagnoses
* Store treatment information
* Monitor treatment duration
* Track discharge status

## Health Worker Management

* Manage doctors, nurses, pharmacists, and specialists
* Store specialization and position details
* Maintain healthcare worker contact information

## Pharmacy Management

* Maintain drug inventory records
* Track manufacturing dates
* Monitor expiry dates

## Payment Management

* Record payments
* Track balances
* Support billing operations

---

# Technologies Used

## Backend

* MySQL

## Programming Language

* Python 3.x

## GUI Framework

* Tkinter

## Database Concepts

* Relational Database Design
* Primary Keys
* Foreign Keys
* Data Integrity Constraints
* Entity Relationships

---

# Database Structure

## Tables

### PatientRecord

Stores patient information.

| Field            | Type         |
| ---------------- | ------------ |
| PatientID        | INT (PK)     |
| FirstName        | VARCHAR(50)  |
| LastName         | VARCHAR(50)  |
| DateOfBirth      | DATE         |
| Gender           | VARCHAR(10)  |
| Address          | VARCHAR(100) |
| PhoneNumber      | VARCHAR(15)  |
| EmergencyContact | VARCHAR(15)  |
| BloodType        | VARCHAR(10)  |
| MedicalHistory   | TEXT         |

---

### HealthWorker

Stores healthcare worker information.

| Field          | Type         |
| -------------- | ------------ |
| WorkerID       | INT (PK)     |
| FirstName      | VARCHAR(50)  |
| LastName       | VARCHAR(50)  |
| Specialization | VARCHAR(50)  |
| PhoneNumber    | VARCHAR(15)  |
| Address        | VARCHAR(100) |
| Position       | VARCHAR(50)  |

---

### Appointment

Stores appointment records.

| Field           | Type        |
| --------------- | ----------- |
| AppointmentID   | INT (PK)    |
| AppointmentDate | DATE        |
| AppointmentTime | DATETIME    |
| WorkerName      | VARCHAR(50) |
| PatientID       | INT (FK)    |
| WorkerID        | INT (FK)    |

---

### Diagnosis_treatment

Stores diagnosis and treatment information.

| Field                   | Type        |
| ----------------------- | ----------- |
| Diagnosis_treatmentID   | INT (PK)    |
| Diagnosis_treatmentName | VARCHAR(50) |
| Diagnosis_treatmentType | VARCHAR(50) |
| TreatmentDuration       | VARCHAR(50) |
| Discharge_status        | VARCHAR(50) |
| DrugType                | VARCHAR(50) |
| PatientID               | INT (FK)    |

---

### Payment

Stores payment information.

| Field      | Type          |
| ---------- | ------------- |
| PaymentID  | INT (PK)      |
| AmountPaid | DECIMAL(10,2) |
| Balance    | DECIMAL(10,2) |

---

### Pharmacy

Stores medication records.

| Field             | Type        |
| ----------------- | ----------- |
| PharmacyID        | INT (PK)    |
| PharmacyName      | VARCHAR(50) |
| DrugName          | VARCHAR(50) |
| ExpiryDate        | DATE        |
| ManufacturingDate | DATE        |

---

# Entity Relationships

PatientRecord (1) ──── (M) Appointment

HealthWorker (1) ──── (M) Appointment

PatientRecord (1) ──── (M) Diagnosis_treatment

The database enforces referential integrity using foreign key constraints.

---

# Application Modules

## Dashboard

Displays:

* Total registered patients
* Emergency cases
* Normal cases

## Register Patient

Allows users to:

* Register new patients
* Capture demographic information
* Set emergency priority

## Current Queue

Displays:

* Queue position
* Patient details
* Emergency status

## Search Patient

Provides:

* Quick patient lookup
* Patient information retrieval

---

# Installation Guide

## Clone the Repository

```bash
git clone https://github.com/yourusername/clinic-queue-management-system.git
cd clinic-queue-management-system
```

## Install Python

Ensure Python 3.10 or later is installed.

```bash
python --version
```

## Create Database

```sql
CREATE DATABASE ClinicQueueManagement;
USE ClinicQueueManagement;
```

## Import SQL Scripts

Run all CREATE TABLE statements followed by INSERT statements.

## Run Application

```bash
python main.py
```

---

# Sample Users

Healthcare workers include:

* Doctors
* Nurses
* Pharmacists
* Surgeons
* Laboratory Technologists
* Radiographers

The database contains sample patient, appointment, treatment, pharmacy, and payment records for testing purposes.

---

# Future Enhancements

* User authentication system
* Role-based access control
* SMS notifications
* Email reminders
* Prescription management
* Automated billing
* Reporting and analytics
* Real-time queue tracking
* Web and mobile application integration

---

# Author

Salamatu Angela Yankuba

Diploma in Information Technology

Project Title:
**Clinic Queue Management System**

Year:
**2026**

---

# Acknowledgements

This project was developed for academic and educational purposes to demonstrate the application of database management systems, software engineering principles, and healthcare information systems.
