create database if not exists login_system_db;
use login_system_db;
create table if not exists users(
id_user int auto_increment primary key,
username varchar(50) not null unique,
password varchar(256) not null,
nombre varchar(50) not null 
);
insert into users(username, password, nombre) SELECT 'admin', 'admin123', 'Administrador'
WHERE NOT EXISTS (SELECT 1 FROM users WHERE username = 'admin');