function validateSignup() {
    const username = document.getElementById("username").value.trim();
    const password = document.getElementById("password").value.trim();
    const confirmPassword = document.getElementById("confirmPassword").value.trim();
    const errorMsg = document.getElementById("error-msg");

    errorMsg.textContent = "";

    // Username must be at least 6 characters
    if (username.length < 6) {
        errorMsg.textContent = "Username must be at least 6 characters.";
        return false;
    }

    // Password: at least 8 characters, with uppercase, lowercase, digit
    const strongPasswordRegex = /^(?=.*[a-z])(?=.*[A-Z])(?=.*\d).{8,}$/;
    if (!strongPasswordRegex.test(password)) {
        errorMsg.textContent = "Password must be at least 8 characters and include uppercase, lowercase, and a number.";
        return false;
    }

    // Passwords must match
    if (password !== confirmPassword) {
        errorMsg.textContent = "Passwords do not match.";
        return false;
    }

    return true;
}
