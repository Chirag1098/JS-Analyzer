/*
    RookieApp Main JS
*/


const API_URL = "https://api.rookieapp.local";


const USERS_ENDPOINT = "/api/users";


console.log(
    "Fetching users from:",
    USERS_ENDPOINT
);


localStorage.setItem(
    "theme",
    "dark"
);


fetch(
    USERS_ENDPOINT
)
.then(
    response => response.json()
)
.catch(
    error => console.log(error)
);