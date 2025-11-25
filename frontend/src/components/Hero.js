import React from 'react';
import { Container, Row, Col, Button } from 'react-bootstrap';

const Hero = () => {
  return (
    <section id="home" className="hero-section">
      <Container>
        <Row className="align-items-center min-vh-100">
          <Col lg={6}>
            <h1 className="hero-title">
              Rénovation Écotech
            </h1>
            <p className="hero-subtitle">
              Des solutions de rénovation innovantes et écologiques pour transformer 
              votre habitat avec des matériaux durables et des technologies vertes.
            </p>
            <div className="hero-buttons">
              <Button variant="primary" size="lg" className="me-3" href="#services">
                Découvrir nos Services
              </Button>
              <Button variant="outline-primary" size="lg" href="#contact">
                Devis Gratuit
              </Button>
            </div>
          </Col>
          <Col lg={6}>
            <div className="hero-image">
              <img 
                src="https://images.unsplash.com/photo-1549517045-bc93de075e53?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80"
                alt="Rénovation écologique moderne"
                className="img-fluid rounded shadow"
                style={{ maxHeight: '500px', objectFit: 'cover', width: '100%' }}
              />
            </div>
          </Col>
        </Row>
      </Container>
    </section>
  );
};

export default Hero;