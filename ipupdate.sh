#!/bin/bash

# Команда для обновления IP на DNSExit

command="curl https://api.dnsexit.com/dns/ud/?apikey=PULJTqpO4c1yQky6A4No78TyI8S3i8 -d host=icehub.work.gd"



# Логирование

if [ -d "/var/log" ]; then

 command="$command >> /var/log/ipupdate.log"

fi



# Проверка существующего crontab

existing_crontab=$(crontab -l 2>/dev/null)

if [[ $existing_crontab == *"$command"* ]]; then

    echo "Scheduled job already exists in crontab."

else

    new_crontab="${existing_crontab}

*/12 * * * * $command"

    echo "$new_crontab" | crontab -

    echo "Job added successfully"

    crontab -l | grep curl

fi

