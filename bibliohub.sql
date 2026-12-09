CREATE DATABASE iei_n4_c1;

USE iei_n4_c1;

CREATE USER 'iei-n4-c1'@'localhost' IDENTIFIED BY 'iein4c1';

GRANT ALL PRIVILEGES ON iei_n4_c1.* TO 'iei-n4-c1'@'localhost';

FLUSH PRIVILEGES;