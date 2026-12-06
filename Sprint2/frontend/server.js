// load the things we need
const express = require('express');
const axios = require('axios');

const app = express();

// set the view engine to ejs
app.set('view engine', 'ejs');

// lets us read the data sent by forms
app.use(express.urlencoded({ extended: true }));

// address of the Flask API from sprint 1
const API = 'https://two368-final-for-render-1.onrender.com/api';

// these find a name from an id, so primary keys are never shown on a page
function customerName(customers, id) {
    for (let i = 0; i < customers.length; i++) {
        if (customers[i].id == id) {
            return customers[i].firstname + ' ' + customers[i].lastname;
        }
    }
}

function categoryName(categories, id) {
    for (let i = 0; i < categories.length; i++) {
        if (categories[i].id == id) {
            return categories[i].categoryname;
        }
    }
}

function equipmentName(equipment, id) {
    for (let i = 0; i < equipment.length; i++) {
        if (equipment[i].id == id) {
            return equipment[i].equipmentname;
        }
    }
}


// home page
app.get('/', function(req, res) {
    res.render('pages/index');
});


//////////////////// CUSTOMERS ////////////////////

app.get('/customers', function(req, res) {
    axios.get(API + '/customer/all')
    .then((response) => {
        res.render('pages/customers', { customers: response.data });
    });
});

app.post('/customers/add', function(req, res) {
    axios.post(API + '/customer', {
        firstname: req.body.firstname,
        lastname: req.body.lastname,
        email: req.body.email
    })
    .then(() => {
        res.redirect('/customers');
    });
});

app.post('/customers/edit', function(req, res) {
    axios.get(API + '/customer?id=' + req.body.id)
    .then((response) => {
        res.render('pages/customer-edit', { customer: response.data[0] });
    });
});

app.post('/customers/update', function(req, res) {
    axios.put(API + '/customer', {
        id: req.body.id,
        firstname: req.body.firstname,
        lastname: req.body.lastname,
        email: req.body.email
    })
    .then(() => {
        res.redirect('/customers');
    });
});

app.post('/customers/delete', function(req, res) {
    axios.delete(API + '/customer', { data: { id: req.body.id } })
    .then(() => {
        res.redirect('/customers');
    })
    .catch((error) => {
        res.send(error.response.data); // customer still has transactions
    });
});

// view customer rentals: pick a customer
app.get('/customer-rentals', function(req, res) {
    axios.get(API + '/customer/all')
    .then((response) => {
        res.render('pages/customer-rentals', { customers: response.data, selected: null });
    });
});

// view customer rentals: show the chosen customer's rentals and returns
app.post('/customer-rentals', function(req, res) {
    axios.get(API + '/customer/all')
    .then((customerResponse) => {
        axios.get(API + '/equipment/all')
        .then((equipmentResponse) => {
            axios.get(API + '/customer/rentals?id=' + req.body.customerid)
            .then((response) => {
                const customers = customerResponse.data;
                const equipment = equipmentResponse.data;
                const rentals = response.data.rentals;
                const returns = response.data.returns;

                for (let i = 0; i < rentals.length; i++) {
                    rentals[i].equipment = equipmentName(equipment, rentals[i].equipmentid);
                }
                for (let i = 0; i < returns.length; i++) {
                    returns[i].equipment = equipmentName(equipment, returns[i].equipmentid);
                }

                res.render('pages/customer-rentals', {
                    customers: customers,
                    selected: {
                        id: req.body.customerid,
                        name: customerName(customers, req.body.customerid),
                        rentals: rentals,
                        returns: returns
                    }
                });
            });
        });
    });
});


//////////////////// CATEGORIES ////////////////////

app.get('/categories', function(req, res) {
    axios.get(API + '/category/all')
    .then((response) => {
        res.render('pages/categories', { categories: response.data });
    });
});

app.post('/categories/add', function(req, res) {
    axios.post(API + '/category', {
        categoryname: req.body.categoryname,
        description: req.body.description
    })
    .then(() => {
        res.redirect('/categories');
    });
});

app.post('/categories/edit', function(req, res) {
    axios.get(API + '/category?id=' + req.body.id)
    .then((response) => {
        res.render('pages/category-edit', { category: response.data[0] });
    });
});

app.post('/categories/update', function(req, res) {
    axios.put(API + '/category', {
        id: req.body.id,
        categoryname: req.body.categoryname,
        description: req.body.description
    })
    .then(() => {
        res.redirect('/categories');
    });
});

app.post('/categories/delete', function(req, res) {
    axios.delete(API + '/category', { data: { id: req.body.id } })
    .then(() => {
        res.redirect('/categories');
    })
    .catch((error) => {
        res.send(error.response.data); // category still has equipment
    });
});


//////////////////// EQUIPMENT ////////////////////

app.get('/equipment', function(req, res) {
    axios.get(API + '/equipment/all')
    .then((equipmentResponse) => {
        axios.get(API + '/category/all')
        .then((categoryResponse) => {
            const equipment = equipmentResponse.data;
            const categories = categoryResponse.data;

            for (let i = 0; i < equipment.length; i++) {
                equipment[i].categoryname = categoryName(categories, equipment[i].categoryid);
            }

            res.render('pages/equipment', { equipment: equipment, categories: categories });
        });
    });
});

app.post('/equipment/add', function(req, res) {
    axios.post(API + '/equipment', {
        equipmentname: req.body.equipmentname,
        categoryid: req.body.categoryid,
        dailyrate: req.body.dailyrate,
        quantityavailable: req.body.quantityavailable
    })
    .then(() => {
        res.redirect('/equipment');
    });
});

app.post('/equipment/edit', function(req, res) {
    axios.get(API + '/equipment?id=' + req.body.id)
    .then((equipmentResponse) => {
        axios.get(API + '/category/all')
        .then((categoryResponse) => {
            res.render('pages/equipment-edit', {
                item: equipmentResponse.data[0],
                categories: categoryResponse.data
            });
        });
    });
});

app.post('/equipment/update', function(req, res) {
    axios.put(API + '/equipment', {
        id: req.body.id,
        equipmentname: req.body.equipmentname,
        categoryid: req.body.categoryid,
        dailyrate: req.body.dailyrate,
        quantityavailable: req.body.quantityavailable
    })
    .then(() => {
        res.redirect('/equipment');
    });
});

app.post('/equipment/delete', function(req, res) {
    axios.delete(API + '/equipment', { data: { id: req.body.id } })
    .then(() => {
        res.redirect('/equipment');
    })
    .catch((error) => {
        res.send(error.response.data); // equipment still has transactions
    });
});

// view current inventory
app.get('/inventory', function(req, res) {
    axios.get(API + '/inventory')
    .then((response) => {
        res.render('pages/inventory', { inventory: response.data });
    });
});


//////////////////// RENTAL TRANSACTIONS ////////////////////

app.get('/rentals', function(req, res) {
    axios.get(API + '/rental/all')
    .then((rentalResponse) => {
        axios.get(API + '/customer/all')
        .then((customerResponse) => {
            axios.get(API + '/equipment/all')
            .then((equipmentResponse) => {
                const rentals = rentalResponse.data;
                const customers = customerResponse.data;
                const equipment = equipmentResponse.data;

                for (let i = 0; i < rentals.length; i++) {
                    rentals[i].customer = customerName(customers, rentals[i].customerid);
                    rentals[i].equipment = equipmentName(equipment, rentals[i].equipmentid);
                }

                res.render('pages/rentals', { rentals: rentals, customers: customers, equipment: equipment });
            });
        });
    });
});

app.post('/rentals/add', function(req, res) {
    axios.post(API + '/rental', {
        customerid: req.body.customerid,
        equipmentid: req.body.equipmentid,
        quantity: parseInt(req.body.quantity) // the API compares this with a number
    })
    .then(() => {
        res.redirect('/rentals');
    })
    .catch((error) => {
        res.send(error.response.data); // not enough inventory
    });
});

app.post('/rentals/update', function(req, res) {
    axios.put(API + '/rental', {
        id: req.body.id,
        quantity: parseInt(req.body.quantity) // the API compares this with a number
    })
    .then(() => {
        res.redirect('/rentals');
    })
    .catch((error) => {
        res.send(error.response.data); // not enough inventory
    });
});

app.post('/rentals/delete', function(req, res) {
    axios.delete(API + '/rental', { data: { id: req.body.id } })
    .then(() => {
        res.redirect('/rentals');
    });
});


//////////////////// RETURN TRANSACTIONS ////////////////////

app.get('/returns', function(req, res) {
    axios.get(API + '/return/all')
    .then((returnResponse) => {
        axios.get(API + '/customer/all')
        .then((customerResponse) => {
            axios.get(API + '/equipment/all')
            .then((equipmentResponse) => {
                const returns = returnResponse.data;
                const customers = customerResponse.data;
                const equipment = equipmentResponse.data;

                for (let i = 0; i < returns.length; i++) {
                    returns[i].customer = customerName(customers, returns[i].customerid);
                    returns[i].equipment = equipmentName(equipment, returns[i].equipmentid);
                }

                res.render('pages/returns', { returns: returns, customers: customers, equipment: equipment });
            });
        });
    });
});

app.post('/returns/add', function(req, res) {
    axios.post(API + '/return', {
        customerid: req.body.customerid,
        equipmentid: req.body.equipmentid,
        quantity: parseInt(req.body.quantity) // the API compares this with a number
    })
    .then(() => {
        res.redirect('/returns');
    })
    .catch((error) => {
        res.send(error.response.data); // returning more than rented
    });
});

app.post('/returns/update', function(req, res) {
    axios.put(API + '/return', {
        id: req.body.id,
        quantity: parseInt(req.body.quantity) // the API compares this with a number
    })
    .then(() => {
        res.redirect('/returns');
    })
    .catch((error) => {
        res.send(error.response.data); // returning more than rented
    });
});

app.post('/returns/delete', function(req, res) {
    axios.delete(API + '/return', { data: { id: req.body.id } })
    .then(() => {
        res.redirect('/returns');
    });
});


app.listen(process.env.PORT || 8080);
console.log('8080 is the magic port');
