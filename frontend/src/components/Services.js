import React from 'react';
import { Container, Row, Col, Card } from 'react-bootstrap';

const Services = () => {
  const services = [
    {
      title: "Rénovation Complète",
      description: "Transformation complète de votre espace de vie avec des matériaux écologiques.",
      icon: "🏠"
    },
    {
      title: "Isolation Thermique",
      description: "Solutions d'isolation performantes pour réduire votre consommation d'énergie.",
      icon: "❄️"
    },
    {
      title: "Énergies Renouvelables",
      description: "Installation de panneaux solaires et systèmes énergétiques durables.",
      icon: "☀️"
    },
    {
      title: "Rénovation Économique",
      description: "Des solutions adaptées à votre budget sans compromis sur la qualité.",
      icon: "💰"
    }
  ];

  return (
    <section id="services" className="services-section py-5">
      <Container>
        <Row className="text-center mb-5">
          <Col>
            <h2 className="section-title">Nos Services</h2>
            <p className="section-subtitle">
              Des solutions complètes pour votre projet de rénovation écologique
            </p>
          </Col>
        </Row>
        <Row>
          {services.map((service, index) => (
            <Col lg={3} md={6} key={index} className="mb-4">
              <Card className="service-card h-100">
                <Card.Body className="text-center">
                  <div className="service-icon mb-3">
                    {service.icon}
                  </div>
                  <Card.Title>{service.title}</Card.Title>
                  <Card.Text>{service.description}</Card.Text>
                </Card.Body>
              </Card>
            </Col>
          ))}
        </Row>
      </Container>
    </section>
  );
};

export default Services;