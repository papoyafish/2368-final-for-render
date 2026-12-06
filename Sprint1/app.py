import datetime
import flask
import creds
from sql import create_connection
from sql import execute_query
from sql import execute_read_query
from flask import jsonify
from flask import request, make_response

#setting up an application name
app = flask.Flask(__name__) #sets up the application
app.config["DEBUG"] = True #allow to show errors in browser

@app.route('/', methods=['GET'])
def home():
    return "<h1>EQUIPMENT RENTAL API</h1>"


#CUSTOMER

@app.route('/api/customer/all', methods=['GET'])
def customer_all():
    myCreds = creds.Creds()
    conn = create_connection(myCreds.conString, myCreds.userName, myCreds.password, myCreds.dbName)
    sql = "SELECT * FROM customer"
    customers = execute_read_query(conn, sql)
    return jsonify(customers)

@app.route('/api/customer', methods=['GET'])
def customer_id():
    if 'id' in request.args:
        id = int(request.args['id'])
    else:
        return "ERROR"
    myCreds = creds.Creds()
    conn = create_connection(myCreds.conString, myCreds.userName, myCreds.password, myCreds.dbName)
    sql = "SELECT * FROM customer WHERE id = %s" % (id)
    results = execute_read_query(conn, sql)
    return jsonify(results)

@app.route('/api/customer', methods=['POST'])
def customer_add():
    request_data = request.get_json()
    newfirstname = request_data['firstname']
    newlastname = request_data['lastname']
    newemail = request_data['email']

    myCreds = creds.Creds()
    conn = create_connection(myCreds.conString, myCreds.userName, myCreds.password, myCreds.dbName)
    sql = "INSERT INTO customer (firstname, lastname, email) VALUES ('%s', '%s', '%s')" % (newfirstname, newlastname, newemail)
    execute_query(conn, sql)
    return "add successful"

@app.route('/api/customer', methods=['PUT'])
def customer_update():
    request_data = request.get_json()
    idToUpdate = request_data['id']
    newfirstname = request_data['firstname']
    newlastname = request_data['lastname']
    newemail = request_data['email']

    myCreds = creds.Creds()
    conn = create_connection(myCreds.conString, myCreds.userName, myCreds.password, myCreds.dbName)
    sql = """
    UPDATE customer
    SET firstname = '%s', lastname = '%s', email = '%s'
    WHERE id = %s """ % (newfirstname, newlastname, newemail, idToUpdate)
    execute_query(conn, sql)
    return "update successful"

@app.route('/api/customer', methods=['DELETE'])
def customer_delete():
    request_data = request.get_json()
    idToDelete = request_data['id']

    myCreds = creds.Creds()
    conn = create_connection(myCreds.conString, myCreds.userName, myCreds.password, myCreds.dbName)

    # a customer that has transactions can not be deleted
    rentals = execute_read_query(conn, "SELECT * FROM rentaltransaction WHERE customerid = %s" % (idToDelete))
    returns = execute_read_query(conn, "SELECT * FROM returntransaction WHERE customerid = %s" % (idToDelete))
    if len(rentals) > 0 or len(returns) > 0:
        return make_response("ERROR: delete this customer's transactions first", 400)

    sql = "DELETE FROM customer WHERE id = %s" % (idToDelete)
    execute_query(conn, sql)
    return "delete successful"

# view customer rentals
@app.route('/api/customer/rentals', methods=['GET'])
def customer_rentals():
    if 'id' in request.args:
        id = int(request.args['id'])
    else:
        return "ERROR"
    myCreds = creds.Creds()
    conn = create_connection(myCreds.conString, myCreds.userName, myCreds.password, myCreds.dbName)
    rentals = execute_read_query(conn, "SELECT * FROM rentaltransaction WHERE customerid = %s" % (id))
    returns = execute_read_query(conn, "SELECT * FROM returntransaction WHERE customerid = %s" % (id))
    results = {
        "rentals": rentals,
        "returns": returns
    }
    return jsonify(results)


#CATEGORY

@app.route('/api/category/all', methods=['GET'])
def category_all():
    myCreds = creds.Creds()
    conn = create_connection(myCreds.conString, myCreds.userName, myCreds.password, myCreds.dbName)
    sql = "SELECT * FROM category"
    categories = execute_read_query(conn, sql)
    return jsonify(categories)

@app.route('/api/category', methods=['GET'])
def category_id():
    if 'id' in request.args:
        id = int(request.args['id'])
    else:
        return "ERROR"
    myCreds = creds.Creds()
    conn = create_connection(myCreds.conString, myCreds.userName, myCreds.password, myCreds.dbName)
    sql = "SELECT * FROM category WHERE id = %s" % (id)
    results = execute_read_query(conn, sql)
    return jsonify(results)

@app.route('/api/category', methods=['POST'])
def category_add():
    request_data = request.get_json()
    newcategoryname = request_data['categoryname']
    newdescription = request_data['description']

    myCreds = creds.Creds()
    conn = create_connection(myCreds.conString, myCreds.userName, myCreds.password, myCreds.dbName)
    sql = "INSERT INTO category (categoryname, description) VALUES ('%s', '%s')" % (newcategoryname, newdescription)
    execute_query(conn, sql)
    return "add successful"

@app.route('/api/category', methods=['PUT'])
def category_update():
    request_data = request.get_json()
    idToUpdate = request_data['id']
    newcategoryname = request_data['categoryname']
    newdescription = request_data['description']

    myCreds = creds.Creds()
    conn = create_connection(myCreds.conString, myCreds.userName, myCreds.password, myCreds.dbName)
    sql = """
    UPDATE category
    SET categoryname = '%s', description = '%s'
    WHERE id = %s """ % (newcategoryname, newdescription, idToUpdate)
    execute_query(conn, sql)
    return "update successful"

@app.route('/api/category', methods=['DELETE'])
def category_delete():
    request_data = request.get_json()
    idToDelete = request_data['id']

    myCreds = creds.Creds()
    conn = create_connection(myCreds.conString, myCreds.userName, myCreds.password, myCreds.dbName)

    # a category that still has equipment can not be deleted
    equipment = execute_read_query(conn, "SELECT * FROM equipment WHERE categoryid = %s" % (idToDelete))
    if len(equipment) > 0:
        return make_response("ERROR: delete the equipment in this category first", 400)

    sql = "DELETE FROM category WHERE id = %s" % (idToDelete)
    execute_query(conn, sql)
    return "delete successful"


#EQUIPMENT

@app.route('/api/equipment/all', methods=['GET'])
def equipment_all():
    myCreds = creds.Creds()
    conn = create_connection(myCreds.conString, myCreds.userName, myCreds.password, myCreds.dbName)
    sql = "SELECT * FROM equipment"
    equipment = execute_read_query(conn, sql)
    return jsonify(equipment)

@app.route('/api/equipment', methods=['GET'])
def equipment_id():
    if 'id' in request.args:
        id = int(request.args['id'])
    else:
        return "ERROR"
    myCreds = creds.Creds()
    conn = create_connection(myCreds.conString, myCreds.userName, myCreds.password, myCreds.dbName)
    sql = "SELECT * FROM equipment WHERE id = %s" % (id)
    results = execute_read_query(conn, sql)
    return jsonify(results)

@app.route('/api/equipment', methods=['POST'])
def equipment_add():
    request_data = request.get_json()
    newequipmentname = request_data['equipmentname']
    newcategoryid = request_data['categoryid']
    newdailyrate = request_data['dailyrate']
    newquantityavailable = request_data['quantityavailable']

    myCreds = creds.Creds()
    conn = create_connection(myCreds.conString, myCreds.userName, myCreds.password, myCreds.dbName)
    sql = "INSERT INTO equipment (equipmentname, categoryid, dailyrate, quantityavailable) VALUES ('%s', %s, %s, %s)" % (newequipmentname, newcategoryid, newdailyrate, newquantityavailable)
    execute_query(conn, sql)
    return "add successful"

@app.route('/api/equipment', methods=['PUT'])
def equipment_update():
    request_data = request.get_json()
    idToUpdate = request_data['id']
    newequipmentname = request_data['equipmentname']
    newcategoryid = request_data['categoryid']
    newdailyrate = request_data['dailyrate']
    newquantityavailable = request_data['quantityavailable']

    myCreds = creds.Creds()
    conn = create_connection(myCreds.conString, myCreds.userName, myCreds.password, myCreds.dbName)
    sql = """
    UPDATE equipment
    SET equipmentname = '%s', categoryid = %s, dailyrate = %s, quantityavailable = %s
    WHERE id = %s """ % (newequipmentname, newcategoryid, newdailyrate, newquantityavailable, idToUpdate)
    execute_query(conn, sql)
    return "update successful"

@app.route('/api/equipment', methods=['DELETE'])
def equipment_delete():
    request_data = request.get_json()
    idToDelete = request_data['id']

    myCreds = creds.Creds()
    conn = create_connection(myCreds.conString, myCreds.userName, myCreds.password, myCreds.dbName)

    # equipment that has transactions can not be deleted
    rentals = execute_read_query(conn, "SELECT * FROM rentaltransaction WHERE equipmentid = %s" % (idToDelete))
    returns = execute_read_query(conn, "SELECT * FROM returntransaction WHERE equipmentid = %s" % (idToDelete))
    if len(rentals) > 0 or len(returns) > 0:
        return make_response("ERROR: delete this equipment's transactions first", 400)

    sql = "DELETE FROM equipment WHERE id = %s" % (idToDelete)
    execute_query(conn, sql)
    return "delete successful"

# view current inventory
@app.route('/api/inventory', methods=['GET'])
def inventory():
    myCreds = creds.Creds()
    conn = create_connection(myCreds.conString, myCreds.userName, myCreds.password, myCreds.dbName)
    sql = "SELECT * FROM equipment"
    equipment = execute_read_query(conn, sql)
    results = []
    for item in equipment:
        results.append({"equipmentname": item['equipmentname'], "quantityavailable": item['quantityavailable']})
    return jsonify(results)


#RENTAL TRANSACTION

@app.route('/api/rental/all', methods=['GET'])
def rental_all():
    myCreds = creds.Creds()
    conn = create_connection(myCreds.conString, myCreds.userName, myCreds.password, myCreds.dbName)
    sql = "SELECT * FROM rentaltransaction"
    rentals = execute_read_query(conn, sql)
    return jsonify(rentals)

@app.route('/api/rental', methods=['GET'])
def rental_id():
    if 'id' in request.args:
        id = int(request.args['id'])
    else:
        return "ERROR"
    myCreds = creds.Creds()
    conn = create_connection(myCreds.conString, myCreds.userName, myCreds.password, myCreds.dbName)
    sql = "SELECT * FROM rentaltransaction WHERE id = %s" % (id)
    results = execute_read_query(conn, sql)
    return jsonify(results)

@app.route('/api/rental', methods=['POST'])
def rental_add():
    request_data = request.get_json()
    newcustomerid = request_data['customerid']
    newequipmentid = request_data['equipmentid']
    newquantity = request_data['quantity']
    today = datetime.date.today()  # date is generated automatically

    myCreds = creds.Creds()
    conn = create_connection(myCreds.conString, myCreds.userName, myCreds.password, myCreds.dbName)
    equipment = execute_read_query(conn, "SELECT * FROM equipment WHERE id = %s" % (newequipmentid))
    available = equipment[0]['quantityavailable']

    # business rule: equipment can not be rented if there is not enough inventory
    if newquantity > available:
        return make_response("ERROR: not enough inventory", 400)

    sql = "INSERT INTO rentaltransaction (date, customerid, equipmentid, quantity) VALUES ('%s', %s, %s, %s)" % (today, newcustomerid, newequipmentid, newquantity)
    execute_query(conn, sql)

    # take the rented units out of inventory
    newavailable = available - newquantity
    sql = "UPDATE equipment SET quantityavailable = %s WHERE id = %s" % (newavailable, newequipmentid)
    execute_query(conn, sql)
    return "add successful"

@app.route('/api/rental', methods=['PUT'])
def rental_update():
    request_data = request.get_json()
    idToUpdate = request_data['id']
    newquantity = request_data['quantity']

    myCreds = creds.Creds()
    conn = create_connection(myCreds.conString, myCreds.userName, myCreds.password, myCreds.dbName)
    rental = execute_read_query(conn, "SELECT * FROM rentaltransaction WHERE id = %s" % (idToUpdate))
    oldquantity = rental[0]['quantity']
    equipmentid = rental[0]['equipmentid']
    equipment = execute_read_query(conn, "SELECT * FROM equipment WHERE id = %s" % (equipmentid))
    available = equipment[0]['quantityavailable']

    # business rule: there must be enough inventory for any extra units
    extra = newquantity - oldquantity
    if extra > available:
        return make_response("ERROR: not enough inventory", 400)

    sql = "UPDATE rentaltransaction SET quantity = %s WHERE id = %s" % (newquantity, idToUpdate)
    execute_query(conn, sql)

    newavailable = available - extra
    sql = "UPDATE equipment SET quantityavailable = %s WHERE id = %s" % (newavailable, equipmentid)
    execute_query(conn, sql)
    return "update successful"

@app.route('/api/rental', methods=['DELETE'])
def rental_delete():
    request_data = request.get_json()
    idToDelete = request_data['id']

    myCreds = creds.Creds()
    conn = create_connection(myCreds.conString, myCreds.userName, myCreds.password, myCreds.dbName)
    rental = execute_read_query(conn, "SELECT * FROM rentaltransaction WHERE id = %s" % (idToDelete))
    quantity = rental[0]['quantity']
    equipmentid = rental[0]['equipmentid']
    equipment = execute_read_query(conn, "SELECT * FROM equipment WHERE id = %s" % (equipmentid))
    available = equipment[0]['quantityavailable']

    sql = "DELETE FROM rentaltransaction WHERE id = %s" % (idToDelete)
    execute_query(conn, sql)

    # put the units back into inventory
    newavailable = available + quantity
    sql = "UPDATE equipment SET quantityavailable = %s WHERE id = %s" % (newavailable, equipmentid)
    execute_query(conn, sql)
    return "delete successful"


#RETURN TRANSACTION

@app.route('/api/return/all', methods=['GET'])
def return_all():
    myCreds = creds.Creds()
    conn = create_connection(myCreds.conString, myCreds.userName, myCreds.password, myCreds.dbName)
    sql = "SELECT * FROM returntransaction"
    returns = execute_read_query(conn, sql)
    return jsonify(returns)

@app.route('/api/return', methods=['GET'])
def return_id():
    if 'id' in request.args:
        id = int(request.args['id'])
    else:
        return "ERROR"
    myCreds = creds.Creds()
    conn = create_connection(myCreds.conString, myCreds.userName, myCreds.password, myCreds.dbName)
    sql = "SELECT * FROM returntransaction WHERE id = %s" % (id)
    results = execute_read_query(conn, sql)
    return jsonify(results)

@app.route('/api/return', methods=['POST'])
def return_add():
    request_data = request.get_json()
    newcustomerid = request_data['customerid']
    newequipmentid = request_data['equipmentid']
    newquantity = request_data['quantity']
    today = datetime.date.today()  # date is generated automatically

    myCreds = creds.Creds()
    conn = create_connection(myCreds.conString, myCreds.userName, myCreds.password, myCreds.dbName)

    # add up how many units this customer rented and returned of this equipment
    rentals = execute_read_query(conn, "SELECT * FROM rentaltransaction WHERE customerid = %s AND equipmentid = %s" % (newcustomerid, newequipmentid))
    returns = execute_read_query(conn, "SELECT * FROM returntransaction WHERE customerid = %s AND equipmentid = %s" % (newcustomerid, newequipmentid))
    totalrented = 0
    for rental in rentals:
        totalrented = totalrented + rental['quantity']
    totalreturned = 0
    for ret in returns:
        totalreturned = totalreturned + ret['quantity']
    currentlyrented = totalrented - totalreturned

    # business rule: a customer may never return more units than currently rented
    if newquantity > currentlyrented:
        return make_response("ERROR: customer can not return more than they currently have rented", 400)

    sql = "INSERT INTO returntransaction (date, customerid, equipmentid, quantity) VALUES ('%s', %s, %s, %s)" % (today, newcustomerid, newequipmentid, newquantity)
    execute_query(conn, sql)

    # put the returned units back into inventory
    equipment = execute_read_query(conn, "SELECT * FROM equipment WHERE id = %s" % (newequipmentid))
    newavailable = equipment[0]['quantityavailable'] + newquantity
    sql = "UPDATE equipment SET quantityavailable = %s WHERE id = %s" % (newavailable, newequipmentid)
    execute_query(conn, sql)
    return "add successful"

@app.route('/api/return', methods=['PUT'])
def return_update():
    request_data = request.get_json()
    idToUpdate = request_data['id']
    newquantity = request_data['quantity']

    myCreds = creds.Creds()
    conn = create_connection(myCreds.conString, myCreds.userName, myCreds.password, myCreds.dbName)
    ret = execute_read_query(conn, "SELECT * FROM returntransaction WHERE id = %s" % (idToUpdate))
    oldquantity = ret[0]['quantity']
    customerid = ret[0]['customerid']
    equipmentid = ret[0]['equipmentid']

    # add up how many units this customer rented and returned of this equipment
    rentals = execute_read_query(conn, "SELECT * FROM rentaltransaction WHERE customerid = %s AND equipmentid = %s" % (customerid, equipmentid))
    returns = execute_read_query(conn, "SELECT * FROM returntransaction WHERE customerid = %s AND equipmentid = %s" % (customerid, equipmentid))
    totalrented = 0
    for rental in rentals:
        totalrented = totalrented + rental['quantity']
    totalreturned = 0
    for r in returns:
        totalreturned = totalreturned + r['quantity']

    # business rule: a customer may never return more units than currently rented
    if totalreturned - oldquantity + newquantity > totalrented:
        return make_response("ERROR: customer can not return more than they currently have rented", 400)

    sql = "UPDATE returntransaction SET quantity = %s WHERE id = %s" % (newquantity, idToUpdate)
    execute_query(conn, sql)

    equipment = execute_read_query(conn, "SELECT * FROM equipment WHERE id = %s" % (equipmentid))
    newavailable = equipment[0]['quantityavailable'] + (newquantity - oldquantity)
    sql = "UPDATE equipment SET quantityavailable = %s WHERE id = %s" % (newavailable, equipmentid)
    execute_query(conn, sql)
    return "update successful"

@app.route('/api/return', methods=['DELETE'])
def return_delete():
    request_data = request.get_json()
    idToDelete = request_data['id']

    myCreds = creds.Creds()
    conn = create_connection(myCreds.conString, myCreds.userName, myCreds.password, myCreds.dbName)
    ret = execute_read_query(conn, "SELECT * FROM returntransaction WHERE id = %s" % (idToDelete))
    quantity = ret[0]['quantity']
    equipmentid = ret[0]['equipmentid']
    equipment = execute_read_query(conn, "SELECT * FROM equipment WHERE id = %s" % (equipmentid))
    available = equipment[0]['quantityavailable']

    sql = "DELETE FROM returntransaction WHERE id = %s" % (idToDelete)
    execute_query(conn, sql)

    # the units count as rented again, so take them back out of inventory
    newavailable = available - quantity
    sql = "UPDATE equipment SET quantityavailable = %s WHERE id = %s" % (newavailable, equipmentid)
    execute_query(conn, sql)
    return "delete successful"


if __name__ == '__main__':
    app.run()
