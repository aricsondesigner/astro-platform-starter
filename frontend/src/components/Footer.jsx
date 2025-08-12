import React from 'react';
import { Music, Instagram, Linkedin, Mail, Heart, ArrowUp } from 'lucide-react';
import { contactInfo } from '../data/mock';

const Footer = () => {
  const scrollToTop = () => {
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  const currentYear = new Date().getFullYear();

  return (
    <footer className="bg-black border-t border-gray-800">
      <div className="container mx-auto px-4 py-12">
        <div className="grid md:grid-cols-4 gap-8">
          {/* Brand */}
          <div className="md:col-span-2">
            <div className="flex items-center space-x-2 mb-4">
              <div className="bg-gradient-to-r from-purple-500 to-pink-500 p-2 rounded-lg">
                <Music className="h-6 w-6 text-white" />
              </div>
              <div>
                <h3 className="text-xl font-bold text-white">Alex Santos</h3>
                <p className="text-sm text-gray-400 font-mono">DESIGN MUSICAL</p>
              </div>
            </div>
            <p className="text-gray-300 mb-6 max-w-md">
              Especialista em design gráfico para o mercado musical. 
              Transformando a identidade visual de bandas e artistas há mais de 5 anos.
            </p>
            <div className="flex space-x-4">
              <a
                href={`https://instagram.com/${contactInfo.social.instagram.replace('@', '')}`}
                target="_blank"
                rel="noopener noreferrer"
                className="bg-gray-800 p-3 rounded-lg text-gray-300 hover:text-white hover:bg-gray-700 transition-colors"
              >
                <Instagram className="h-5 w-5" />
              </a>
              <a
                href={`https://linkedin.com/in/${contactInfo.social.linkedin}`}
                target="_blank"
                rel="noopener noreferrer"
                className="bg-gray-800 p-3 rounded-lg text-gray-300 hover:text-white hover:bg-gray-700 transition-colors"
              >
                <Linkedin className="h-5 w-5" />
              </a>
              <a
                href={`mailto:${contactInfo.email}`}
                className="bg-gray-800 p-3 rounded-lg text-gray-300 hover:text-white hover:bg-gray-700 transition-colors"
              >
                <Mail className="h-5 w-5" />
              </a>
            </div>
          </div>

          {/* Quick Links */}
          <div>
            <h4 className="text-white font-semibold mb-4">Links rápidos</h4>
            <ul className="space-y-2">
              <li>
                <a href="#home" className="text-gray-300 hover:text-white transition-colors">
                  Início
                </a>
              </li>
              <li>
                <a href="#portfolio" className="text-gray-300 hover:text-white transition-colors">
                  Portfólio
                </a>
              </li>
              <li>
                <a href="#templates" className="text-gray-300 hover:text-white transition-colors">
                  Templates
                </a>
              </li>
              <li>
                <a href="#about" className="text-gray-300 hover:text-white transition-colors">
                  Sobre
                </a>
              </li>
              <li>
                <a href="#contact" className="text-gray-300 hover:text-white transition-colors">
                  Contato
                </a>
              </li>
            </ul>
          </div>

          {/* Services */}
          <div>
            <h4 className="text-white font-semibold mb-4">Serviços</h4>
            <ul className="space-y-2">
              <li>
                <span className="text-gray-300">Capas de álbum</span>
              </li>
              <li>
                <span className="text-gray-300">Flyers de show</span>
              </li>
              <li>
                <span className="text-gray-300">Agendas de eventos</span>
              </li>
              <li>
                <span className="text-gray-300">Banners streaming</span>
              </li>
              <li>
                <span className="text-gray-300">Social media</span>
              </li>
              <li>
                <span className="text-gray-300">Templates editáveis</span>
              </li>
            </ul>
          </div>
        </div>

        {/* Bottom Bar */}
        <div className="border-t border-gray-800 mt-12 pt-8 flex flex-col md:flex-row justify-between items-center">
          <div className="flex items-center text-gray-300 mb-4 md:mb-0">
            <span>© {currentYear} Alex Santos Design.</span>
            <span className="mx-2">Feito com</span>
            <Heart className="h-4 w-4 text-red-500 mx-1" />
            <span>para a música brasileira.</span>
          </div>
          
          <button
            onClick={scrollToTop}
            className="bg-gradient-to-r from-purple-500 to-pink-500 p-3 rounded-full text-white hover:from-purple-600 hover:to-pink-600 transition-all duration-300 transform hover:scale-110"
          >
            <ArrowUp className="h-5 w-5" />
          </button>
        </div>
      </div>
    </footer>
  );
};

export default Footer;