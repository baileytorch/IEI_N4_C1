CREATE DATABASE iei_n4_c2;

CREATE USER 'iei_n4_c2'@'localhost' IDENTIFIED BY 'iei_n4_c2';

GRANT ALL PRIVILEGES ON iei_n4_c2.* TO 'iei_n4_c2'@'localhost';

FLUSH PRIVILEGES;