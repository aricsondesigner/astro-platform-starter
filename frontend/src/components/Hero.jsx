import React from 'react';
import { ArrowRight, Play, Star, Users, Award } from 'lucide-react';

const Hero = () => {
  return (
    <section id="home" className="relative min-h-screen bg-gradient-to-br from-gray-900 via-black to-gray-900 flex items-center overflow-hidden">
      {/* Background Elements */}
      <div className="absolute inset-0">
        <div className="absolute top-20 left-10 w-72 h-72 bg-purple-500/10 rounded-full blur-3xl"></div>
        <div className="absolute bottom-20 right-10 w-96 h-96 bg-pink-500/10 rounded-full blur-3xl"></div>
        <div className="absolute top-1/2 left-1/2 transform -translate-x-1/2 -translate-y-1/2 w-[800px] h-[800px] bg-gradient-to-r from-purple-500/5 to-pink-500/5 rounded-full blur-3xl"></div>
      </div>

      <div className="container mx-auto px-4 py-20 relative z-10">
        <div className="grid lg:grid-cols-2 gap-12 items-center">
          {/* Content */}
          <div className="space-y-8">
            <div className="space-y-4">
              <div className="inline-flex items-center px-4 py-2 rounded-full bg-purple-500/10 border border-purple-500/20 text-purple-300 text-sm font-medium">
                <Star className="h-4 w-4 mr-2" />
                Designer especialista em música
              </div>
              
              <h1 className="text-5xl lg:text-7xl font-bold text-white leading-tight">
                Design que
                <span className="bg-gradient-to-r from-purple-400 to-pink-400 bg-clip-text text-transparent block">
                  amplifica
                </span>
                sua música
              </h1>
              
              <p className="text-xl text-gray-300 leading-relaxed max-w-2xl">
                Especialista em design gráfico para bandas e artistas. Capas de álbum, flyers de shows, 
                agendas e templates editáveis que fazem sua música se destacar visualmente.
              </p>
            </div>

            {/* Stats */}
            <div className="flex flex-wrap gap-8">
              <div className="text-center">
                <div className="text-3xl font-bold text-white">150+</div>
                <div className="text-gray-400 text-sm">Projetos concluídos</div>
              </div>
              <div className="text-center">
                <div className="text-3xl font-bold text-white">5+</div>
                <div className="text-gray-400 text-sm">Anos de experiência</div>
              </div>
              <div className="text-center">
                <div className="text-3xl font-bold text-white">50+</div>
                <div className="text-gray-400 text-sm">Bandas atendidas</div>
              </div>
            </div>

            {/* CTA Buttons */}
            <div className="flex flex-col sm:flex-row gap-4">
              <button className="group bg-gradient-to-r from-purple-500 to-pink-500 text-white px-8 py-4 rounded-full font-semibold hover:from-purple-600 hover:to-pink-600 transition-all duration-300 transform hover:scale-105 flex items-center justify-center">
                Ver portfólio
                <ArrowRight className="ml-2 h-5 w-5 group-hover:translate-x-1 transition-transform" />
              </button>
              
              <button className="group border-2 border-gray-600 text-white px-8 py-4 rounded-full font-semibold hover:border-white hover:bg-white/5 transition-all duration-300 flex items-center justify-center">
                <Play className="mr-2 h-5 w-5" />
                Templates à venda
              </button>
            </div>
          </div>

          {/* Visual Element */}
          <div className="relative">
            <div className="relative z-10">
              {/* Main showcase image */}
              <div className="relative">
                <img
                  src="https://images.unsplash.com/photo-1493225457124-a3eb161ffa5f?w=600&h=800&fit=crop"
                  alt="Design showcase"
                  className="w-full max-w-md mx-auto rounded-2xl shadow-2xl transform rotate-3 hover:rotate-0 transition-transform duration-500"
                />
                
                {/* Floating elements */}
                <div className="absolute -top-6 -left-6 bg-purple-500 text-white px-4 py-2 rounded-lg font-semibold shadow-lg transform -rotate-12 hover:rotate-0 transition-transform duration-300">
                  Capa de Álbum
                </div>
                
                <div className="absolute -bottom-4 -right-4 bg-pink-500 text-white px-4 py-2 rounded-lg font-semibold shadow-lg transform rotate-12 hover:rotate-0 transition-transform duration-300">
                  Flyer de Show
                </div>
              </div>

              {/* Secondary images */}
              <div className="absolute -bottom-8 -left-8 opacity-60">
                <img
                  src="https://images.unsplash.com/photo-1524368535928-5b5e00ddc76b?w=200&h=300&fit=crop"
                  alt="Flyer design"
                  className="w-24 h-36 rounded-lg shadow-lg transform -rotate-12"
                />
              </div>
              
              <div className="absolute -top-8 -right-8 opacity-60">
                <img
                  src="https://images.unsplash.com/photo-1415201364774-f6f0bb35f28f?w=200&h=300&fit=crop"
                  alt="Streaming banner"
                  className="w-24 h-36 rounded-lg shadow-lg transform rotate-12"
                />
              </div>
            </div>

            {/* Background glow */}
            <div className="absolute inset-0 bg-gradient-to-r from-purple-500/20 to-pink-500/20 rounded-2xl blur-2xl scale-110"></div>
          </div>
        </div>
      </div>

      {/* Scroll indicator */}
      <div className="absolute bottom-8 left-1/2 transform -translate-x-1/2 animate-bounce">
        <div className="w-6 h-10 border-2 border-gray-400 rounded-full flex justify-center">
          <div className="w-1 h-3 bg-gray-400 rounded-full mt-2 animate-pulse"></div>
        </div>
      </div>
    </section>
  );
};

export default Hero;