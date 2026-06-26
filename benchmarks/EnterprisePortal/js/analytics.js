const ANALYTICS_URL=
"https://analytics.enterprise.local";

const TRACK_ENDPOINT=
"/api/track";

function collectAnalytics(){

    fetch(TRACK_ENDPOINT);

}

console.log(
    ANALYTICS_URL
);