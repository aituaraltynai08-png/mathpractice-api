// Log in and create an account.

function viewLogin() {
  app.innerHTML = `
    <div class="auth">
      <section class="auth-side">
        <h1>Learn math your way</h1>
        <p>One account for everything:</p>
        <ul>
          <li>video lessons and notes for grades 5–11</li>
          <li>mini tests after every lesson</li>
          <li>homework with deadlines from your teacher</li>
          <li>your progress, badges and mistakes in one place</li>
        </ul>
        <p class="meta" style="color:#9fb0e6">Demo: student1@mail.kz or teacher@mail.kz, password password123</p>
      </section>
      <section class="auth-forms">
        <p class="msg error">${esc(flash)}</p>
        <form onsubmit="onLogin(event)">
          <h2>Log in</h2>
          <label>Email <input name="email" type="email" required autocomplete="email"></label>
          <label>Password <input name="password" type="password" required autocomplete="current-password"></label>
          <button>Log in</button>
          <p id="login-msg" class="msg"></p>
        </form>
        <form onsubmit="onRegister(event)">
          <h2>New here? Create an account</h2>
          <label>Name <input name="name" required minlength="2"></label>
          <label>Email <input name="email" type="email" required autocomplete="email"></label>
          <label>Password (8 characters or more)
            <input name="password" type="password" required minlength="8" maxlength="72" autocomplete="new-password"></label>
          <label>I am a
            <select name="role"><option value="student">Student</option><option value="teacher">Teacher</option></select></label>
          <button class="quiet">Create account</button>
          <p id="register-msg" class="msg"></p>
        </form>
      </section>
    </div>`;
  flash = "";
}

async function logIn(email, password) {
  const data = await post("/auth/login", { email, password });
  localStorage.setItem("token", data.access_token);
  me = await api("/auth/me");
  location.hash = "#/dashboard";
}

async function onLogin(event) {
  event.preventDefault();
  const { email, password } = formJSON(event.target);
  try { await logIn(email, password); }
  catch (err) { setMsg("login-msg", err.message, "error"); }
}

async function onRegister(event) {
  event.preventDefault();
  const body = formJSON(event.target);
  try {
    await post("/auth/register", body);
    await logIn(body.email, body.password);        // log in right after registration
  } catch (err) {
    setMsg("register-msg", err.message, "error");
  }
}
