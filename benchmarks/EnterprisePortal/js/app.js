const API_BASE="https://enterprise.local";

const PROFILE_ENDPOINT="/api/profile";

const USER_ENDPOINT="/api/users";

sessionStorage.setItem(
    "department",
    "Engineering"
);

fetch(PROFILE_ENDPOINT);

fetch(USER_ENDPOINT);