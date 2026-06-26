const DASHBOARD="/api/dashboard";

const ADMIN_USERS="/api/admin/users";

const role="Administrator";

const management=true;

function openDashboard(){

    fetch(DASHBOARD);

    fetch(ADMIN_USERS);

}