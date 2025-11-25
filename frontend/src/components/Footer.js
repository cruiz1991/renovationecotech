import React from 'react';
import { Container, Row, Col } from 'react-bootstrap';

const Footer = () => {
  return (
    <footer className="footer bg-dark text-white py-5">
      <Container>
        <Row>
          <Col lg={4} md={6} className="mb-4">
            <h5>Rénovation Écotech</h5>
            <p>
              Votre partenaire pour des rénovations écologiques et économiques. 
              Nous transformons votre habitat avec des solutions durables.
            </p>
          </Col>
          <Col lg={4} md={6} className="mb-4">
            <h5>Contact</h5>
            <p>
              📞 01 23 45 67 89<br/>
              ✉️ contact@renovationecotech.com<br/>
              📍 Paris, France
            </p>
          </Col>
          <Col lg={4} md={6} className="mb-4">
            <h5>Liens Rapides</h5>
            <ul className="list-unstyled">
              <li><a href="#home" className="text-white text-decoration-none">Accueil</a></li>
              <li><a href="#services" className="text-white text-decoration-none">Services</a></li>
              <li><a href="#projects" className="text-white text-decoration-none">Projets</a></li>
              <li><a href="#contact" className="text-white text-decoration-none">Contact</a></li>
            </ul>
          </Col>
        </Row>
        <hr className="my-4" />
        <Row>
          <Col className="text-center">
            <p>&copy; 2024 Rénovation Écotech. Tous droits réservés.</p>
          </Col>
        </Row>
      </Container>
    </footer>
  );
};

export default Footer;