import React from 'react';
import { Star, Quote } from 'lucide-react';
import { testimonials } from '../data/mock';

const Testimonials = () => {
  return (
    <section className="py-20 bg-black">
      <div className="container mx-auto px-4">
        {/* Header */}
        <div className="text-center mb-16">
          <div className="inline-flex items-center px-4 py-2 rounded-full bg-yellow-500/10 border border-yellow-500/20 text-yellow-300 text-sm font-medium mb-4">
            <Star className="h-4 w-4 mr-2" />
            Depoimentos
          </div>
          <h2 className="text-4xl lg:text-5xl font-bold text-white mb-6">
            O que dizem os
            <span className="bg-gradient-to-r from-yellow-400 to-orange-400 bg-clip-text text-transparent"> artistas</span>
          </h2>
          <p className="text-xl text-gray-300 max-w-3xl mx-auto">
            A satisfação dos meus clientes é minha maior recompensa. 
            Veja o que bandas e artistas falam sobre meu trabalho.
          </p>
        </div>

        {/* Testimonials Grid */}
        <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-8">
          {testimonials.map((testimonial) => (
            <div
              key={testimonial.id}
              className="bg-gray-900 p-8 rounded-2xl border border-gray-800 hover:border-gray-600 transition-all duration-300 transform hover:scale-105 shadow-xl hover:shadow-2xl"
            >
              {/* Quote Icon */}
              <div className="mb-6">
                <Quote className="h-10 w-10 text-yellow-400 opacity-50" />
              </div>

              {/* Content */}
              <p className="text-gray-300 mb-6 text-lg leading-relaxed">
                "{testimonial.content}"
              </p>

              {/* Rating */}
              <div className="flex items-center mb-6">
                <div className="flex space-x-1">
                  {[...Array(testimonial.rating)].map((_, i) => (
                    <Star key={i} className="h-5 w-5 fill-yellow-400 text-yellow-400" />
                  ))}
                </div>
              </div>

              {/* Author */}
              <div className="flex items-center">
                <img
                  src={testimonial.image}
                  alt={testimonial.name}
                  className="w-12 h-12 rounded-full object-cover mr-4 border-2 border-gray-700"
                />
                <div>
                  <h4 className="text-white font-bold text-lg">{testimonial.name}</h4>
                  <p className="text-gray-400 text-sm">{testimonial.band}</p>
                </div>
              </div>
            </div>
          ))}
        </div>

        {/* Bottom CTA */}
        <div className="text-center mt-16 p-8 bg-gradient-to-r from-yellow-900/30 to-orange-900/30 rounded-2xl border border-yellow-500/20">
          <h3 className="text-2xl font-bold text-white mb-4">
            Pronto para elevar sua identidade visual?
          </h3>
          <p className="text-gray-300 mb-6 max-w-2xl mx-auto">
            Junte-se às dezenas de bandas que já transformaram sua presença visual com meu trabalho. 
            Vamos criar algo incrível juntos?
          </p>
          <button className="bg-gradient-to-r from-yellow-500 to-orange-500 text-black px-8 py-4 rounded-full font-bold hover:from-yellow-600 hover:to-orange-600 transition-all duration-300 transform hover:scale-105">
            Iniciar meu projeto
          </button>
        </div>
      </div>
    </section>
  );
};

export default Testimonials;