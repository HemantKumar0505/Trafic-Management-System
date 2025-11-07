-- Create database first (run in MySQL once): 
-- CREATE DATABASE traffic_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
-- USE traffic_db;

DROP TABLE IF EXISTS challans;
DROP TABLE IF EXISTS vehicles;
DROP TABLE IF EXISTS violations;
DROP TABLE IF EXISTS officers;
DROP TABLE IF EXISTS drivers;

CREATE TABLE drivers (
  driver_id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(100) NOT NULL,
  address VARCHAR(200) NOT NULL,
  age INT NOT NULL,
  phone VARCHAR(20) NOT NULL,
  license_no VARCHAR(50) NOT NULL UNIQUE
);

CREATE TABLE officers (
  officer_id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(100) NOT NULL,
  rank VARCHAR(50) NOT NULL
);

CREATE TABLE violations (
  violation_id INT AUTO_INCREMENT PRIMARY KEY,
  violation_type VARCHAR(100) NOT NULL,
  description VARCHAR(255) NOT NULL,
  fine_amount DECIMAL(10,2) NOT NULL
);

CREATE TABLE vehicles (
  vehicle_id INT AUTO_INCREMENT PRIMARY KEY,
  driver_id INT NOT NULL,
  registration_no VARCHAR(50) NOT NULL UNIQUE,
  model_no VARCHAR(50) NOT NULL,
  vehicle_type VARCHAR(30) NOT NULL,
  FOREIGN KEY (driver_id) REFERENCES drivers(driver_id)
    ON UPDATE CASCADE ON DELETE RESTRICT
);

CREATE TABLE challans (
  challan_id INT AUTO_INCREMENT PRIMARY KEY,
  vehicle_id INT NOT NULL,
  officer_id INT NOT NULL,
  violation_id INT NOT NULL,
  zone VARCHAR(50) NOT NULL,
  location VARCHAR(100) NOT NULL,
  date DATE NOT NULL,
  fine_status ENUM('PAID','UNPAID') NOT NULL DEFAULT 'UNPAID',
  FOREIGN KEY (vehicle_id) REFERENCES vehicles(vehicle_id)
    ON UPDATE CASCADE ON DELETE RESTRICT,
  FOREIGN KEY (officer_id) REFERENCES officers(officer_id)
    ON UPDATE CASCADE ON DELETE RESTRICT,
  FOREIGN KEY (violation_id) REFERENCES violations(violation_id)
    ON UPDATE CASCADE ON DELETE RESTRICT
);

-- Sample seed data
INSERT INTO drivers(name,address,age,phone,license_no) VALUES
('Ayush Dinda','Delhi',21,'9990001111','DL-AYU-1001'),
('Basundhara Bera','Kolkata',21,'9990001112','WB-BAS-1002'),
('Devansh Kumar','Patna',22,'9990001113','BR-DEV-1003'),
('Geetanjali','Delhi',22,'9990001114','DL-GEE-1004'),
('Hemant Kumar','Ranchi',22,'9990001115','JH-HEM-1005'),
('Paramita Jana','Delhi',21,'9990001116','DL-PAR-1006');

INSERT INTO officers(name,rank) VALUES
('Officer Arjun','SI'),
('Officer Meera','ASI'),
('Officer Ravi','SI');

INSERT INTO violations(violation_type,description,fine_amount) VALUES
('Overspeeding','Exceeded speed limits',1000.00),
('No Helmet','Riding without helmet',500.00),
('Signal Jumping','Did not stop at red light',1500.00);

INSERT INTO vehicles(driver_id,registration_no,model_no,vehicle_type) VALUES
(1,'DL01AB1234','Swift-2019','Car'),
(2,'WB08CD5678','Splendor-2018','Bike'),
(3,'BR03EF2468','Pulsar-2020','Bike'),
(4,'DL02GH1357','Activa-2017','Scooter'),
(5,'JH05IJ9753','i20-2021','Car'),
(6,'DL03KL8642','City-2016','Car');

INSERT INTO challans(vehicle_id,officer_id,violation_id,zone,location,date,fine_status) VALUES
(1,1,1,'North','Pitampura','2025-10-01','UNPAID'),
(2,2,2,'East','Salt Lake','2025-10-02','PAID'),
(3,1,3,'Central','Dak Bungalow','2025-10-05','UNPAID'),
(4,3,2,'North','Kamla Nagar','2025-10-06','PAID'),
(1,2,3,'West','Punjabi Bagh','2025-10-10','PAID'),
(6,1,1,'South','Saket','2025-10-12','UNPAID');
