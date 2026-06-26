function initializeVault(){

    fetch("/service/data");

    sessionStorage.setItem(

        "session",

        "initialized"

    );

}