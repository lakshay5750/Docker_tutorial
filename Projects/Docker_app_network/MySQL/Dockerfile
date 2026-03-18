FROM  mysql:8.0

env MYSQL_ROOT_PASSWORD=rootpassword    
env MYSQL_DATABASE=mydatabase

copy ./init.sql /docker-entrypoint-initdb.d/

expose 3307
