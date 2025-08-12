import React, { useState } from 'react';
import { Menu, X, Music, ShoppingBag, User, Search } from 'lucide-react';

const Header = () => {
  const [isMenuOpen, setIsMenuOpen] = useState(false);

  const toggleMenu = () => {
    setIsMenuOpen(!isMenuOpen);
  };

  return (
    <header className="bg-black/95 backdrop-blur-sm border-b border-gray-800 sticky top-0 z-50">
      <div className="container mx-auto px-4 py-4">
        <div className="flex items-center justify-between">
          {/* Logo */}
          <div className="flex items-center space-x-2">
            <div className="bg-gradient-to-r from-purple-500 to-pink-500 p-2 rounded-lg">
              <Music className="h-6 w-6 text-white" />
            </div>
            <div>
              <h1 className="text-xl font-bold text-white">Alex Santos</h1>
              <p className="text-sm text-gray-400 font-mono">DESIGN MUSICAL</p>
            </div>
          </div>

          {/* Desktop Navigation */}
          <nav className="hidden md:flex items-center space-x-8">
            <a href="#home" className="text-gray-300 hover:text-white transition-colors font-medium">
              Início
            </a>
            <a href="#portfolio" className="text-gray-300 hover:text-white transition-colors font-medium">
              Portfólio
            </a>
            <a href="#templates" className="text-gray-300 hover:text-white transition-colors font-medium">
              Templates
            </a>
            <a href="#about" className="text-gray-300 hover:text-white transition-colors font-medium">
              Sobre
            </a>
            <a href="#contact" className="text-gray-300 hover:text-white transition-colors font-medium">
              Contato
            </a>
          </nav>

          {/* Desktop Actions */}
          <div className="hidden md:flex items-center space-x-4">
            <button className="text-gray-300 hover:text-white transition-colors p-2">
              <Search className="h-5 w-5" />
            </button>
            <button className="text-gray-300 hover:text-white transition-colors p-2">
              <ShoppingBag className="h-5 w-5" />
            </button>
            <button className="bg-gradient-to-r from-purple-500 to-pink-500 text-white px-6 py-2 rounded-full font-medium hover:from-purple-600 hover:to-pink-600 transition-all duration-300 transform hover:scale-105">
              Orçamento
            </button>
          </div>

          {/* Mobile Menu Button */}
          <button
            onClick={toggleMenu}
            className="md:hidden text-white p-2"
          >
            {isMenuOpen ? <X className="h-6 w-6" /> : <Menu className="h-6 w-6" />}
          </button>
        </div>

        {/* Mobile Menu */}
        {isMenuOpen && (
          <div className="md:hidden absolute top-full left-0 right-0 bg-black/95 backdrop-blur-sm border-b border-gray-800">
            <nav className="px-4 py-6 space-y-4">
              <a
                href="#home"
                className="block text-gray-300 hover:text-white transition-colors font-medium py-2"
                onClick={toggleMenu}
              >
                Início
              </a>
              <a
                href="#portfolio"
                className="block text-gray-300 hover:text-white transition-colors font-medium py-2"
                onClick={toggleMenu}
              >
                Portfólio
              </a>
              <a
                href="#templates"
                className="block text-gray-300 hover:text-white transition-colors font-medium py-2"
                onClick={toggleMenu}
              >
                Templates
              </a>
              <a
                href="#about"
                className="block text-gray-300 hover:text-white transition-colors font-medium py-2"
                onClick={toggleMenu}
              >
                Sobre
              </a>
              <a
                href="#contact"
                className="block text-gray-300 hover:text-white transition-colors font-medium py-2"
                onClick={toggleMenu}
              >
                Contato
              </a>
              <div className="pt-4 border-t border-gray-800 flex flex-col space-y-3">
                <button className="flex items-center text-gray-300 hover:text-white transition-colors">
                  <Search className="h-5 w-5 mr-2" />
                  Buscar
                </button>
                <button className="flex items-center text-gray-300 hover:text-white transition-colors">
                  <ShoppingBag className="h-5 w-5 mr-2" />
                  Carrinho
                </button>
                <button className="bg-gradient-to-r from-purple-500 to-pink-500 text-white px-6 py-2 rounded-full font-medium hover:from-purple-600 hover:to-pink-600 transition-all duration-300 mt-2">
                  Orçamento
                </button>
              </div>
            </nav>
          </div>
        )}
      </div>
    </header>
  );
};

export default Header;