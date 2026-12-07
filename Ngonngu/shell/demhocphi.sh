#!/bin/bash

FILE="$HOME/Baongoc_2400666/data/khoahoc2.csv"

if [ ! -f "$FILE" ]; then
    echo "Khong tim thay file $FILE"
    exit 1
fi

count=0
line_num=0

while IFS=',' read -r ma ten sobuoi hocphi; do
    line_num=$((line_num + 1))
    [ "$line_num" -eq 1 ] && continue
    [ -z "$hocphi" ] && continue

    phi_so=$(echo "$hocphi" | tr -cd '0-9')

    if [ -n "$phi_so" ] && [ "$phi_so" -gt 1000000 ]; then
        count=$((count + 1))
    fi
done < "$FILE"

echo "So khoa hoc co hoc phi > 1.000.000 VND: $count"
