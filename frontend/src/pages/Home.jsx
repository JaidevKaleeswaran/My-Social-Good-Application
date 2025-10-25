import { Link } from 'react-router-dom';
import './Home.css';

function Home() {
  return (
    <div className="home-page">
      <header className="home-header">
        <div className="container">
          <h1 className="home-title">Free Math Lessons</h1>
          <p className="home-subtitle">Master Algebra, Trigonometry, and Calculus with interactive lessons and practice problems</p>
          <Link to="/signup" className="btn btn-primary btn-large">
            Get Started - It's Free!
          </Link>
        </div>
      </header>

      <section className="subjects-section">
        <div className="container">
          <h2 className="section-title">What You'll Learn</h2>
          <div className="subjects-grid">
            <div className="subject-card algebra-card">
              <div className="subject-icon">📐</div>
              <h3>Algebra</h3>
              <p>Master linear equations, quadratic functions, and algebraic problem-solving techniques.</p>
              <ul className="subject-topics">
                <li>Linear Equations & Inequalities</li>
                <li>Quadratic Equations & Functions</li>
                <li>Factoring & Polynomials</li>
              </ul>
            </div>

            <div className="subject-card trig-card">
              <div className="subject-icon">📊</div>
              <h3>Trigonometry</h3>
              <p>Explore trigonometric ratios, identities, and graph transformations.</p>
              <ul className="subject-topics">
                <li>Trigonometric Ratios</li>
                <li>Identities & Formulas</li>
                <li>Graphs of Trig Functions</li>
              </ul>
            </div>

            <div className="subject-card calc-card">
              <div className="subject-icon">∫</div>
              <h3>Calculus</h3>
              <p>Learn limits, derivatives, and their real-world applications.</p>
              <ul className="subject-topics">
                <li>Limits & Continuity</li>
                <li>Derivatives & Differentiation</li>
                <li>Applications of Derivatives</li>
              </ul>
            </div>
          </div>
        </div>
      </section>

      <section className="features-section">
        <div className="container">
          <h2 className="section-title">Why Choose Us?</h2>
          <div className="features-grid">
            <div className="feature">
              <div className="feature-icon">📚</div>
              <h3>Comprehensive Lessons</h3>
              <p>Clear explanations with examples for every concept</p>
            </div>
            <div className="feature">
              <div className="feature-icon">✍️</div>
              <h3>Practice Problems</h3>
              <p>Multiple problems per unit to reinforce learning</p>
            </div>
            <div className="feature">
              <div className="feature-icon">✓</div>
              <h3>Instant Feedback</h3>
              <p>Get detailed explanations for every problem</p>
            </div>
            <div className="feature">
              <div className="feature-icon">📈</div>
              <h3>Track Progress</h3>
              <p>Monitor your learning journey with detailed analytics</p>
            </div>
            <div className="feature">
              <div className="feature-icon">🎓</div>
              <h3>100% Free</h3>
              <p>Quality math education accessible to everyone</p>
            </div>
            <div className="feature">
              <div className="feature-icon">🚀</div>
              <h3>Self-Paced</h3>
              <p>Learn at your own speed, anytime, anywhere</p>
            </div>
          </div>
        </div>
      </section>

      <section className="impact-section">
        <div className="container">
          <h2 className="section-title">Our Social Impact</h2>
          <div className="impact-stats">
            <div className="impact-stat">
              <div className="impact-number">$500-1000</div>
              <div className="impact-label">Saved per family/month in tutoring costs</div>
            </div>
            <div className="impact-stat">
              <div className="impact-number">64</div>
              <div className="impact-label">Practice problems across 8 comprehensive units</div>
            </div>
            <div className="impact-stat">
              <div className="impact-number">100%</div>
              <div className="impact-label">Free - No hidden costs, subscriptions, or paywalls</div>
            </div>
          </div>
          <div className="impact-mission">
            <h3>🌍 Breaking Barriers to Education</h3>
            <p>We believe quality math education should be accessible to everyone, regardless of economic circumstances. 
            This platform empowers students from underserved communities, supports homeschool families, and helps 
            anyone preparing for standardized tests - all completely free. Education is a fundamental right, not a privilege.</p>
          </div>
        </div>
      </section>

      <section className="cta-section">
        <div className="container">
          <h2>Ready to Start Learning?</h2>
          <p>Join students worldwide improving their math skills every day</p>
          <Link to="/signup" className="btn btn-primary btn-large">
            Sign Up Now
          </Link>
        </div>
      </section>

      <footer className="home-footer">
        <div className="container">
          <p>&copy; 2024 Math Lessons. A social good initiative for free education.</p>
        </div>
      </footer>
    </div>
  );
}

export default Home;

