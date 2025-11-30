// Minimal JS for sidebar toggle and profile dropdown (admin dashboard)
(function(){
  const sidebar = document.getElementById('sidebar');
  const menuToggle = document.getElementById('menuToggle');
  const profileBtn = document.getElementById('profileBtn');
  const profileDropdown = document.getElementById('profileDropdown');

  // Toggle sidebar (mobile)
  menuToggle && menuToggle.addEventListener('click', function(){
    sidebar.classList.toggle('open');
  });

  // Profile dropdown toggle
  profileBtn && profileBtn.addEventListener('click', function(e){
    e.stopPropagation();
    const open = profileDropdown.style.display === 'block';
    profileDropdown.style.display = open ? 'none' : 'block';
    profileDropdown.setAttribute('aria-hidden', open ? 'true' : 'false');
  });

  // Close profile dropdown when clicking outside
  document.addEventListener('click', function(e){
    if(profileDropdown && profileDropdown.style.display === 'block'){
      const withinProfile = e.composedPath && e.composedPath().includes(profileBtn);
      if(!withinProfile) { profileDropdown.style.display = 'none'; profileDropdown.setAttribute('aria-hidden','true'); }
    }
  });

  // Close on escape
  document.addEventListener('keydown', function(e){
    if(e.key === 'Escape'){
      sidebar.classList.remove('open');
      if(profileDropdown){profileDropdown.style.display='none';profileDropdown.setAttribute('aria-hidden','true')}
    }
  });

  // Close sidebar on link click (mobile)
  document.querySelectorAll('.nav a').forEach(a=>a.addEventListener('click', ()=>{
    if(window.innerWidth <= 820) sidebar.classList.remove('open');
  }));
})();
