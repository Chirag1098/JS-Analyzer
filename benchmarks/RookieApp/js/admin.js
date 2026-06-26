/*
    Admin Module
*/


const ADMIN_ENDPOINT =
    "/api/admin";


const role =
    "admin";


const privilege =
    "all";


function openAdminDashboard() {

    console.log(
        "Opening admin dashboard"
    );


    fetch(
        ADMIN_ENDPOINT
    );

}


const dashboard = {

    role,

    privilege

};