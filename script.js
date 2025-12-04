// ===== SMOOTH SCROLLING & NAVIGATION =====
document.addEventListener("DOMContentLoaded", () => {
  // Smooth scrolling for navigation links
  const navLinks = document.querySelectorAll('a[href^="#"]')

  navLinks.forEach((link) => {
    link.addEventListener("click", function (e) {
      e.preventDefault()

      const targetId = this.getAttribute("href")
      const targetSection = document.querySelector(targetId)

      if (targetSection) {
        const navHeight = document.querySelector(".navbar").offsetHeight
        const targetPosition = targetSection.offsetTop - navHeight

        window.scrollTo({
          top: targetPosition,
          behavior: "smooth",
        })

        // Close mobile menu if open
        const navMenu = document.querySelector(".nav-menu")
        navMenu.classList.remove("active")
      }
    })
  })
})

// ===== MOBILE HAMBURGER MENU =====
document.addEventListener("DOMContentLoaded", () => {
  const hamburger = document.querySelector(".hamburger")
  const navMenu = document.querySelector(".nav-menu")

  hamburger.addEventListener("click", () => {
    navMenu.classList.toggle("active")

    // Animate hamburger
    hamburger.classList.toggle("active")
  })

  // Close menu when clicking outside
  document.addEventListener("click", (event) => {
    const isClickInsideNav = document.querySelector(".nav-container").contains(event.target)
    if (!isClickInsideNav && navMenu.classList.contains("active")) {
      navMenu.classList.remove("active")
      hamburger.classList.remove("active")
    }
  })
})

// ===== CONTACT FORM HANDLING =====
document.addEventListener("DOMContentLoaded", () => {
  const contactForm = document.getElementById("contactForm")

  if (contactForm) {
    contactForm.addEventListener("submit", (e) => {
      e.preventDefault()

      // Get form values
      const name = document.getElementById("name").value.trim()
      const email = document.getElementById("email").value.trim()
      const message = document.getElementById("message").value.trim()

      // Basic validation
      if (!name || !email || !message) {
        alert("❌ Please fill in all fields!")
        return
      }

      // Email validation
      const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/
      if (!emailRegex.test(email)) {
        alert("❌ Please enter a valid email address!")
        return
      }

      // Success message
      alert(
        `✅ Thanks for reaching out, ${name}!\n\nYour message has been received.\nI'll get back to you as soon as possible at ${email}`,
      )

      // Reset form
      contactForm.reset()
    })
  }
})

// ===== SCROLL ANIMATIONS =====
document.addEventListener("DOMContentLoaded", () => {
  const observerOptions = {
    threshold: 0.1,
    rootMargin: "0px 0px -50px 0px",
  }

  const observer = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        entry.target.style.animation = "fadeInUp 0.6s ease-in-out forwards"
        observer.unobserve(entry.target)
      }
    })
  }, observerOptions)

  // Observe elements with animation-ready class
  const animationElements = document.querySelectorAll(".skill-card, .project-card")
  animationElements.forEach((el) => {
    el.style.opacity = "0"
    observer.observe(el)
  })
})

// ===== NAVBAR ACTIVE LINK HIGHLIGHTING =====
document.addEventListener("DOMContentLoaded", () => {
  window.addEventListener("scroll", () => {
    let current = ""

    const sections = document.querySelectorAll("section")
    sections.forEach((section) => {
      const sectionTop = section.offsetTop
      const sectionHeight = section.clientHeight

      if (pageYOffset >= sectionTop - 200) {
        current = section.getAttribute("id")
      }
    })

    const navLinks = document.querySelectorAll(".nav-link")
    navLinks.forEach((link) => {
      link.classList.remove("active")
      if (link.getAttribute("href").slice(1) === current) {
        link.classList.add("active")
        link.style.color = "var(--accent-blue)"
      } else {
        link.style.color = ""
      }
    })
  })
})

// ===== DYNAMIC ANIMATION ON SCROLL =====
document.addEventListener("DOMContentLoaded", () => {
  // Add scroll progress indicator (optional)
  window.addEventListener("scroll", () => {
    const scrollTop = window.scrollY
    const docHeight = document.documentElement.scrollHeight - window.innerHeight
    const scrollPercent = scrollTop / docHeight

    // You can use this for a progress bar if needed
    // document.documentElement.style.setProperty('--scroll', scrollPercent);
  })
})

// ===== TYPINGEFFECT (OPTIONAL - For Hero Title) =====
function typeText(element, text, speed = 100) {
  element.innerHTML = ""
  let index = 0

  function type() {
    if (index < text.length) {
      element.innerHTML += text.charAt(index)
      index++
      setTimeout(type, speed)
    }
  }

  type()
}

// Uncomment to enable typing effect on page load:
// document.addEventListener('DOMContentLoaded', function() {
//     const heroTitle = document.querySelector('.hero-title');
//     typeText(heroTitle, 'Hi, I\'m Aryan Chauhan', 50);
// });

// ===== PAGE LOAD ANIMATION =====
window.addEventListener("load", () => {
  // Add a subtle fade-in on page load
  document.body.style.animation = "fadeInUp 0.6s ease-in-out"
})

console.log("🚀 Portfolio website loaded successfully!")
