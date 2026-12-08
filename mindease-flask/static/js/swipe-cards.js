// ==================== Swipe Cards Functionality ====================

class SwipeCardsManager {
    constructor(containerId, prevBtnId, nextBtnId) {
        this.container = document.getElementById(containerId);
        this.prevBtn = document.getElementById(prevBtnId);
        this.nextBtn = document.getElementById(nextBtnId);
        
        if (!this.container || !this.prevBtn || !this.nextBtn) return;
        
        this.scrollAmount = 400;
        this.init();
    }
    
    init() {
        this.prevBtn.addEventListener('click', () => this.scroll(-this.scrollAmount));
        this.nextBtn.addEventListener('click', () => this.scroll(this.scrollAmount));
        
        // Detect touch events for mobile swipe
        this.container.addEventListener('touchstart', (e) => this.handleTouchStart(e), false);
        this.container.addEventListener('touchend', (e) => this.handleTouchEnd(e), false);
        
        // Update button states
        this.container.addEventListener('scroll', () => this.updateButtonStates());
        this.updateButtonStates();
    }
    
    scroll(amount) {
        this.container.scrollBy({
            left: amount,
            behavior: 'smooth'
        });
    }
    
    handleTouchStart(e) {
        this.touchStartX = e.changedTouches[0].screenX;
    }
    
    handleTouchEnd(e) {
        this.touchEndX = e.changedTouches[0].screenX;
        const difference = this.touchStartX - this.touchEndX;
        
        if (Math.abs(difference) > 50) {
            if (difference > 0) {
                this.scroll(this.scrollAmount);
            } else {
                this.scroll(-this.scrollAmount);
            }
        }
    }
    
    updateButtonStates() {
        const isAtStart = this.container.scrollLeft === 0;
        const isAtEnd = (this.container.scrollLeft + this.container.clientWidth) >= 
                        (this.container.scrollWidth - 10);
        
        this.prevBtn.disabled = isAtStart;
        this.nextBtn.disabled = isAtEnd;
    }
}

// Initialize on page load
document.addEventListener('DOMContentLoaded', () => {
    // Initialize feature cards swipe
    new SwipeCardsManager('featuresSwipe', 'featuresPrev', 'featuresNext');
    
    // Add any other swipe card initializations here
});

// ==================== Interactive Font Animations ====================

// Animate text on scroll
const observerOptions = {
    threshold: 0.1,
    rootMargin: '0px 0px -50px 0px'
};

const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.style.animationPlayState = 'running';
            entry.target.classList.add('animate-in');
            
            // Animate each word if it has title-word class
            const words = entry.target.querySelectorAll('.title-word');
            if (words.length > 0) {
                words.forEach((word, index) => {
                    word.style.animationDelay = (index * 0.1) + 's';
                });
            }
        }
    });
}, observerOptions);

// Observe all animated elements
document.querySelectorAll('.fade-up, .fade-in-text, .animated-word').forEach(el => {
    observer.observe(el);
});

// Staggered text reveal effect
function createStaggeredReveal(element) {
    const text = element.textContent;
    element.innerHTML = '';
    
    text.split('').forEach((char, index) => {
        const span = document.createElement('span');
        span.textContent = char;
        span.style.animation = `fadeInText 0.6s ease-out forwards`;
        span.style.animationDelay = (index * 0.05) + 's';
        element.appendChild(span);
    });
}

// Apply staggered reveal to headings
document.querySelectorAll('h1, h2, h3').forEach(heading => {
    if (heading.classList.contains('fade-up')) {
        const originalHTML = heading.innerHTML;
        heading.addEventListener('click', () => {
            heading.innerHTML = originalHTML;
        }, { once: true });
    }
});

// Parallax effect on scroll
window.addEventListener('scroll', () => {
    const scrolled = window.pageYOffset;
    const hero = document.querySelector('.floating-image');
    
    if (hero) {
        hero.style.transform = `translateY(${scrolled * 0.5}px)`;
    }
});

// Interactive glow effect on cards
document.querySelectorAll('.feature-card.swipe-card').forEach(card => {
    card.addEventListener('mousemove', (e) => {
        const rect = card.getBoundingClientRect();
        const x = e.clientX - rect.left;
        const y = e.clientY - rect.top;
        
        card.style.setProperty('--mouse-x', x + 'px');
        card.style.setProperty('--mouse-y', y + 'px');
    });
});

// Ripple effect on buttons
document.querySelectorAll('.primary-btn, .secondary-btn').forEach(btn => {
    btn.addEventListener('click', (e) => {
        const ripple = document.createElement('span');
        const rect = btn.getBoundingClientRect();
        const size = Math.max(rect.width, rect.height);
        const x = e.clientX - rect.left - size / 2;
        const y = e.clientY - rect.top - size / 2;
        
        ripple.style.width = ripple.style.height = size + 'px';
        ripple.style.left = x + 'px';
        ripple.style.top = y + 'px';
        ripple.classList.add('ripple');
        
        btn.appendChild(ripple);
        
        setTimeout(() => ripple.remove(), 600);
    });
});

console.log('Interactive features loaded successfully!');
