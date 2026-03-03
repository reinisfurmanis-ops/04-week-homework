@"
# Week 04 Homework — Shopping List CLI + Contacts

## Run Contacts
cd week-04/src
python contacts.py add "Anna Bērziņa" "+371 26123456"
python contacts.py list
python contacts.py search Anna

## Run Shopping List
cd week-04/src/shopping_list

# Step 2/3 format:
python shop.py add Maize 3 1.20
python shop.py list
python shop.py total
python shop.py clear

# Step 3 price database:
python shop.py add Avokado 4
python shop.py add Avokado 2
python shop.py add Avokado 1 1.95
"@ | Out-File -Encoding utf8 .\README.md