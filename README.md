# Shipment Summary

This project reads `orders.csv` and runs a Python report in your web browser. It shows shipped revenue for each warehouse, counts pending and cancelled orders, and identifies the warehouse with the most pending orders. You can also download the report as `summary.txt`.

## How to open the page

Open the published GitHub Pages link in a web browser. The page loads Python using Pyodide, then reads `shipment_summary.py` and `orders.csv` from the same project folder.

For local testing, use a small local web server rather than opening `index.html` directly as a file. The browser needs to fetch the two project files.

## How to change the order data

Open `orders.csv` in a text editor or spreadsheet program. Keep the header row:

`order_id,warehouse,item,quantity,unit_price,status`

Add or edit rows below it. Use `Shipped`, `Pending`, or `Cancelled` for the status. Save the file as `orders.csv` in the same folder as `index.html` and `shipment_summary.py`, then refresh the page. Cancelled orders are counted but are not included in shipped revenue.
