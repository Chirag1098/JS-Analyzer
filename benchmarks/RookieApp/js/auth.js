/*
    Authentication Module
*/


const LOGIN_ENDPOINT = "/api/login";


let jwt = "";


function login() {

    const token = "rookie_token";


    jwt = token;


    localStorage.setItem(
        "token",
        token
    );


    console.log(
        "Logging in..."
    );


    fetch(
        LOGIN_ENDPOINT
    );

}


function logout() {

    sessionStorage.clear();

}


const auth = {

    jwt,

    token: jwt

};