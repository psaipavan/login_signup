function validateLogin() {
    const username = document.getElementById("username").value.trim();
    const password = document.getElementById("password").value.trim();
    const errorMsg = document.getElementById("error-msg");

    errorMsg.textContent = "";  // Clear previous error

    // Username must be at least 6 characters
    if (username.length < 6) {
        errorMsg.textContent = "Username must be at least 6 characters.";
        return false;
    }

    // Password must be at least 8 characters
    if (password.length < 8) {
        errorMsg.textContent = "Password must be at least 8 characters.";
        return false;
    }

    return true;
}
