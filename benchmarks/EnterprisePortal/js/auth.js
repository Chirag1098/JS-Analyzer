const LOGIN_ENDPOINT="/api/login";

const REFRESH_ENDPOINT="/api/token/refresh";

let jwt="";

let oauth="";

function login(){

    jwt="enterprise_jwt";

    oauth="oauth_token";

    localStorage.setItem(
        "jwt",
        jwt
    );

    sessionStorage.setItem(
        "oauth",
        oauth
    );

    fetch(LOGIN_ENDPOINT);

}

function refreshToken(){

    fetch(REFRESH_ENDPOINT);

}