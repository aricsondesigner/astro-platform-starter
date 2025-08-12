import React, { useState } from 'react';
import { Mail, Phone, MapPin, Instagram, Linkedin, Send, CheckCircle } from 'lucide-react';
import { contactInfo } from '../data/mock';

const Contact = () => {
  const [formData, setFormData] = useState({
    name: '',
    email: '',
    band: '',
    project: '',
    message: ''
  });
  const [isSubmitted, setIsSubmitted] = useState(false);

  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value
    });
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    // Aqui seria integrado com o backend
    console.log('Form submitted:', formData);
    setIsSubmitted(true);
    
    // Reset form after 3 seconds
    setTimeout(() => {
      setIsSubmitted(false);
      setFormData({
        name: '',
        email: '',
        band: '',
        project: '',
        message: ''
      });
    }, 3000);
  };

  return (
    <section id="contact" className="py-20 bg-gray-900">
      <div className="container mx-auto px-4">
        {/* Header */}
        <div className="text-center mb-16">
          <div className="inline-flex items-center px-4 py-2 rounded-full bg-green-500/10 border border-green-500/20 text-green-300 text-sm font-medium mb-4">
            <Mail className="h-4 w-4 mr-2" />
            Entre em contato
          </div>
          <h2 className="text-4xl lg:text-5xl font-bold text-white mb-6">
            Vamos criar algo
            <span className="bg-gradient-to-r from-green-400 to-blue-400 bg-clip-text text-transparent"> incrível juntos</span>
          </h2>
          <p className="text-xl text-gray-300 max-w-3xl mx-auto">
            Tem um projeto em mente? Precisa de templates personalizados? 
            Entre em contato e vamos transformar sua visão em realidade visual.
          </p>
        </div>

        <div className="grid lg:grid-cols-2 gap-16">
          {/* Contact Info */}
          <div className="space-y-8">
            <div>
              <h3 className="text-2xl font-bold text-white mb-6">Informações de contato</h3>
              
              <div className="space-y-6">
                <div className="flex items-start">
                  <div className="bg-green-500/10 p-3 rounded-lg mr-4">
                    <Mail className="h-6 w-6 text-green-400" />
                  </div>
                  <div>
                    <h4 className="text-white font-semibold mb-1">Email</h4>
                    <p className="text-gray-300">{contactInfo.email}</p>
                  </div>
                </div>

                <div className="flex items-start">
                  <div className="bg-blue-500/10 p-3 rounded-lg mr-4">
                    <Phone className="h-6 w-6 text-blue-400" />
                  </div>
                  <div>
                    <h4 className="text-white font-semibold mb-1">Telefone</h4>
                    <p className="text-gray-300">{contactInfo.phone}</p>
                  </div>
                </div>

                <div className="flex items-start">
                  <div className="bg-purple-500/10 p-3 rounded-lg mr-4">
                    <MapPin className="h-6 w-6 text-purple-400" />
                  </div>
                  <div>
                    <h4 className="text-white font-semibold mb-1">Localização</h4>
                    <p className="text-gray-300">{contactInfo.location}</p>
                  </div>
                </div>
              </div>
            </div>

            {/* Social Links */}
            <div>
              <h4 className="text-white font-semibold mb-4">Redes sociais</h4>
              <div className="flex space-x-4">
                <a
                  href={`https://instagram.com/${contactInfo.social.instagram.replace('@', '')}`}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="bg-gradient-to-r from-pink-500 to-purple-500 p-3 rounded-lg text-white hover:from-pink-600 hover:to-purple-600 transition-colors"
                >
                  <Instagram className="h-6 w-6" />
                </a>
                <a
                  href={`https://linkedin.com/in/${contactInfo.social.linkedin}`}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="bg-gradient-to-r from-blue-500 to-cyan-500 p-3 rounded-lg text-white hover:from-blue-600 hover:to-cyan-600 transition-colors"
                >
                  <Linkedin className="h-6 w-6" />
                </a>
              </div>
            </div>

            {/* Quick Info */}
            <div className="bg-gray-800 p-6 rounded-xl border border-gray-700">
              <h4 className="text-white font-semibold mb-3">Informações importantes</h4>
              <ul className="space-y-2 text-gray-300">
                <li>• Resposta em até 24 horas</li>
                <li>• Orçamento gratuito sem compromisso</li>
                <li>• Consultoria inicial gratuita</li>
                <li>• Projetos a partir de R$ 150</li>
              </ul>
            </div>
          </div>

          {/* Contact Form */}
          <div className="bg-gray-800 p-8 rounded-2xl border border-gray-700">
            {!isSubmitted ? (
              <form onSubmit={handleSubmit} className="space-y-6">
                <h3 className="text-2xl font-bold text-white mb-6">Envie sua mensagem</h3>
                
                <div className="grid md:grid-cols-2 gap-4">
                  <div>
                    <label className="block text-gray-300 font-medium mb-2">
                      Nome *
                    </label>
                    <input
                      type="text"
                      name="name"
                      value={formData.name}
                      onChange={handleChange}
                      required
                      className="w-full bg-gray-700 border border-gray-600 rounded-lg px-4 py-3 text-white focus:outline-none focus:border-green-400 transition-colors"
                      placeholder="Seu nome"
                    />
                  </div>
                  
                  <div>
                    <label className="block text-gray-300 font-medium mb-2">
                      Email *
                    </label>
                    <input
                      type="email"
                      name="email"
                      value={formData.email}
                      onChange={handleChange}
                      required
                      className="w-full bg-gray-700 border border-gray-600 rounded-lg px-4 py-3 text-white focus:outline-none focus:border-green-400 transition-colors"
                      placeholder="seu@email.com"
                    />
                  </div>
                </div>

                <div className="grid md:grid-cols-2 gap-4">
                  <div>
                    <label className="block text-gray-300 font-medium mb-2">
                      Banda/Artista
                    </label>
                    <input
                      type="text"
                      name="band"
                      value={formData.band}
                      onChange={handleChange}
                      className="w-full bg-gray-700 border border-gray-600 rounded-lg px-4 py-3 text-white focus:outline-none focus:border-green-400 transition-colors"
                      placeholder="Nome da banda"
                    />
                  </div>
                  
                  <div>
                    <label className="block text-gray-300 font-medium mb-2">
                      Tipo de projeto
                    </label>
                    <select
                      name="project"
                      value={formData.project}
                      onChange={handleChange}
                      className="w-full bg-gray-700 border border-gray-600 rounded-lg px-4 py-3 text-white focus:outline-none focus:border-green-400 transition-colors"
                    >
                      <option value="">Selecione</option>
                      <option value="capa">Capa de álbum/EP</option>
                      <option value="flyer">Flyer de show</option>
                      <option value="agenda">Agenda de shows</option>
                      <option value="streaming">Banner streaming</option>
                      <option value="social">Social media</option>
                      <option value="logo">Logo da banda</option>
                      <option value="template">Template personalizado</option>
                      <option value="outro">Outro projeto</option>
                    </select>
                  </div>
                </div>

                <div>
                  <label className="block text-gray-300 font-medium mb-2">
                    Mensagem *
                  </label>
                  <textarea
                    name="message"
                    value={formData.message}
                    onChange={handleChange}
                    required
                    rows={6}
                    className="w-full bg-gray-700 border border-gray-600 rounded-lg px-4 py-3 text-white focus:outline-none focus:border-green-400 transition-colors resize-none"
                    placeholder="Conte-me sobre seu projeto, estilo musical, prazo e orçamento..."
                  />
                </div>

                <button
                  type="submit"
                  className="w-full bg-gradient-to-r from-green-500 to-blue-500 text-white py-4 rounded-lg font-semibold hover:from-green-600 hover:to-blue-600 transition-all duration-300 transform hover:scale-105 flex items-center justify-center"
                >
                  <Send className="h-5 w-5 mr-2" />
                  Enviar mensagem
                </button>
              </form>
            ) : (
              <div className="text-center py-8">
                <CheckCircle className="h-16 w-16 text-green-400 mx-auto mb-4" />
                <h3 className="text-2xl font-bold text-white mb-2">Mensagem enviada!</h3>
                <p className="text-gray-300">
                  Obrigado pelo contato! Responderei em breve.
                </p>
              </div>
            )}
          </div>
        </div>
      </div>
    </section>
  );
};

export default Contact;