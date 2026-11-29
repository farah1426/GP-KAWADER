// Kawader - shared code used by every page: header and footer

function byId(id) {
  return document.getElementById(id);
}

// Menu of the candidate pages (add one line to add a page)
const candidateMenu = [
  { id: "jobs", name: "Jobs", link: "jobs.php" },
  { id: "profile", name: "Profile", link: "profile.php" }
];

// Menu of the HR pages (add one line to add a page)
const hrMenu = [
  { id: "hr-jobs", name: "Job Postings", link: "hr-jobs.html" },
  { id: "hr-candidates", name: "Candidates", link: "hr-candidates.html" }
];

function buildHeader(menu, activePage) {
  return `
    <header class="site-header">
      <div class="header-inner">
        <a href="${menu[0].link}"><img src="../images/KawaderLogo.png" alt="Kawader" class="logo"></a>
        <nav class="nav">
          ${menu.map(page =>
            `<a href="${page.link}" class="${page.id === activePage ? "active" : ""}">${page.name}</a>`
          ).join("")}
        </nav>
        <div class="auth-buttons">
          <a href="home.html" class="auth-link">Sign Out</a>
        </div>
      </div>
    </header>`;
}

const footerHtml = `
  <footer class="site-footer">
    <div class="container">

      <div class="footer-grid">

        <div>
          <img src="../images/KawaderLogoLight.png"
               alt="Kawader" class="footer-logo">


          <p>
            Kawader brings job seekers and HR professionals
            together, making it easier to find opportunities
            and connect with the right talent.
          </p>
        </div>

        <div>
          <h4>Contact Us</h4>

          <span>kawader.support.team@gmail.com</span>
          <span>+966 53 633 8840</span>
        </div>

        <div>
          <h4>Our Approach</h4>

          <span>Connecting talent with opportunities</span>
          <span>Supporting fair candidate evaluation</span>
          <span>Keeping hiring decisions in human hands</span>
        </div>

      </div>

      <div class="copyright">
        &copy; 2026 Kawader. All rights reserved.
      </div>

    </div>
  </footer>`;

const headerBox = byId("site-header");
if (headerBox) {
  const menu = headerBox.dataset.menu === "hr" ? hrMenu : candidateMenu;
  headerBox.innerHTML = buildHeader(menu, headerBox.dataset.active);
}

const footerBox = byId("site-footer");
if (footerBox) footerBox.innerHTML = footerHtml;