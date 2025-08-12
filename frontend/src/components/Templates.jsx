import React, { useState } from 'react';
import { ShoppingCart, Download, Star, Check, Zap, Gift } from 'lucide-react';
import { templates, categories } from '../data/mock';

const Templates = () => {
  const [selectedCategory, setSelectedCategory] = useState('all');
  const [cart, setCart] = useState([]);

  const filteredTemplates = selectedCategory === 'all' 
    ? templates 
    : templates.filter(template => template.category === selectedCategory);

  const addToCart = (template) => {
    setCart([...cart, template]);
    // Aqui seria integrado com sistema de carrinho real
    alert(`${template.title} adicionado ao carrinho!`);
  };

  return (
    <section id="templates" className="py-20 bg-black">
      <div className="container mx-auto px-4">
        {/* Header */}
        <div className="text-center mb-16">
          <div className="inline-flex items-center px-4 py-2 rounded-full bg-green-500/10 border border-green-500/20 text-green-300 text-sm font-medium mb-4">
            <Gift className="h-4 w-4 mr-2" />
            Templates à venda
          </div>
          <h2 className="text-4xl lg:text-5xl font-bold text-white mb-6">
            Templates
            <span className="bg-gradient-to-r from-green-400 to-blue-400 bg-clip-text text-transparent"> Editáveis</span>
          </h2>
          <p className="text-xl text-gray-300 max-w-3xl mx-auto">
            Templates prontos para uso imediato. Editáveis no Photoshop e outros softwares. 
            Ideal para bandas que precisam de material gráfico profissional de forma rápida e econômica.
          </p>
        </div>

        {/* Category Filter */}
        <div className="flex flex-wrap justify-center gap-3 mb-12">
          {categories.map((category) => (
            <button
              key={category.id}
              onClick={() => setSelectedCategory(category.id)}
              className={`px-6 py-3 rounded-full font-medium transition-all duration-300 ${
                selectedCategory === category.id
                  ? 'bg-gradient-to-r from-green-500 to-blue-500 text-white shadow-lg transform scale-105'
                  : 'bg-gray-800 text-gray-300 hover:bg-gray-700 hover:text-white'
              }`}
            >
              {category.name}
            </button>
          ))}
        </div>

        {/* Templates Grid */}
        <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-8">
          {filteredTemplates.map((template) => (
            <div
              key={template.id}
              className="group bg-gray-900 rounded-2xl overflow-hidden hover:transform hover:scale-105 transition-all duration-500 shadow-xl hover:shadow-2xl border border-gray-800 hover:border-gray-600"
            >
              {/* Image */}
              <div className="relative overflow-hidden aspect-[4/5]">
                <img
                  src={template.image}
                  alt={template.title}
                  className="w-full h-full object-cover group-hover:scale-110 transition-transform duration-700"
                />
                
                {/* Price Badge */}
                <div className="absolute top-4 right-4">
                  <div className="bg-gradient-to-r from-green-500 to-blue-500 text-white px-3 py-2 rounded-full font-bold text-lg shadow-lg">
                    R$ {template.price.toFixed(2).replace('.', ',')}
                  </div>
                </div>

                {/* Category Badge */}
                <div className="absolute top-4 left-4">
                  <span className="bg-black/70 backdrop-blur-sm text-white px-3 py-1 rounded-full text-sm font-medium">
                    {template.category.charAt(0).toUpperCase() + template.category.slice(1)}
                  </span>
                </div>

                {/* Format Badge */}
                <div className="absolute bottom-4 left-4">
                  <span className="bg-purple-500 text-white px-2 py-1 rounded text-xs font-bold">
                    {template.format}
                  </span>
                </div>
              </div>

              {/* Content */}
              <div className="p-6">
                <h3 className="text-xl font-bold text-white mb-2 group-hover:text-green-400 transition-colors">
                  {template.title}
                </h3>
                
                <p className="text-gray-300 mb-4 line-clamp-2">
                  {template.description}
                </p>

                {/* Features */}
                <div className="space-y-2 mb-6">
                  {template.features.map((feature, index) => (
                    <div key={index} className="flex items-center text-sm text-gray-300">
                      <Check className="h-4 w-4 text-green-400 mr-2 flex-shrink-0" />
                      {feature}
                    </div>
                  ))}
                </div>

                {/* Rating */}
                <div className="flex items-center mb-4">
                  <div className="flex space-x-1">
                    {[...Array(5)].map((_, i) => (
                      <Star key={i} className="h-4 w-4 fill-yellow-400 text-yellow-400" />
                    ))}
                  </div>
                  <span className="text-sm text-gray-400 ml-2">(4.9)</span>
                </div>

                {/* Actions */}
                <div className="space-y-3">
                  <button
                    onClick={() => addToCart(template)}
                    className="w-full bg-gradient-to-r from-green-500 to-blue-500 text-white py-3 rounded-full font-semibold hover:from-green-600 hover:to-blue-600 transition-all duration-300 transform hover:scale-105 flex items-center justify-center"
                  >
                    <ShoppingCart className="h-5 w-5 mr-2" />
                    Adicionar ao carrinho
                  </button>
                  
                  <button className="w-full bg-gray-800 text-white py-3 rounded-full font-semibold hover:bg-gray-700 transition-all duration-300 flex items-center justify-center border border-gray-600">
                    <Download className="h-5 w-5 mr-2" />
                    Preview grátis
                  </button>
                </div>
              </div>
            </div>
          ))}
        </div>

        {/* Bottom CTA */}
        <div className="text-center mt-16 p-8 bg-gradient-to-r from-purple-900/50 to-pink-900/50 rounded-2xl border border-purple-500/20">
          <div className="flex items-center justify-center mb-4">
            <Zap className="h-8 w-8 text-yellow-400 mr-2" />
            <h3 className="text-2xl font-bold text-white">Template personalizado?</h3>
          </div>
          <p className="text-gray-300 mb-6 max-w-2xl mx-auto">
            Precisa de algo específico? Posso criar um template exclusivo para sua banda ou evento. 
            Entre em contato e vamos conversar sobre seu projeto.
          </p>
          <button className="bg-gradient-to-r from-purple-500 to-pink-500 text-white px-8 py-4 rounded-full font-semibold hover:from-purple-600 hover:to-pink-600 transition-all duration-300 transform hover:scale-105">
            Solicitar orçamento personalizado
          </button>
        </div>
      </div>
    </section>
  );
};

export default Templates;