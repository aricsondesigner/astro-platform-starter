import React from 'react';
import { Award, Calendar, Users, Palette, Zap, Code } from 'lucide-react';
import { aboutInfo } from '../data/mock';

const About = () => {
  const stats = [
    { icon: Calendar, label: 'Anos de experiência', value: '5+' },
    { icon: Users, label: 'Bandas atendidas', value: '50+' },
    { icon: Palette, label: 'Projetos concluídos', value: '150+' },
    { icon: Award, label: 'Templates criados', value: '30+' }
  ];

  return (
    <section id="about" className="py-20 bg-gray-900">
      <div className="container mx-auto px-4">
        <div className="grid lg:grid-cols-2 gap-16 items-center">
          {/* Content */}
          <div className="space-y-8">
            <div>
              <div className="inline-flex items-center px-4 py-2 rounded-full bg-blue-500/10 border border-blue-500/20 text-blue-300 text-sm font-medium mb-4">
                <Award className="h-4 w-4 mr-2" />
                Sobre mim
              </div>
              
              <h2 className="text-4xl lg:text-5xl font-bold text-white mb-6">
                {aboutInfo.name}
                <span className="block text-2xl lg:text-3xl bg-gradient-to-r from-blue-400 to-purple-400 bg-clip-text text-transparent mt-2">
                  {aboutInfo.title}
                </span>
              </h2>
              
              <p className="text-xl text-gray-300 leading-relaxed">
                {aboutInfo.description}
              </p>
            </div>

            {/* Stats */}
            <div className="grid grid-cols-2 gap-6">
              {stats.map((stat, index) => (
                <div key={index} className="bg-gray-800 p-6 rounded-xl border border-gray-700 hover:border-gray-600 transition-colors">
                  <stat.icon className="h-8 w-8 text-blue-400 mb-3" />
                  <div className="text-2xl font-bold text-white mb-1">{stat.value}</div>
                  <div className="text-gray-400 text-sm">{stat.label}</div>
                </div>
              ))}
            </div>

            {/* Skills */}
            <div>
              <h3 className="text-xl font-bold text-white mb-4">Especialidades</h3>
              <div className="flex flex-wrap gap-3">
                {aboutInfo.skills.map((skill, index) => (
                  <span
                    key={index}
                    className="bg-gradient-to-r from-blue-500/10 to-purple-500/10 border border-blue-500/20 text-blue-300 px-4 py-2 rounded-full text-sm font-medium hover:from-blue-500/20 hover:to-purple-500/20 transition-colors"
                  >
                    {skill}
                  </span>
                ))}
              </div>
            </div>
          </div>

          {/* Image & Visual Elements */}
          <div className="relative">
            <div className="relative z-10">
              {/* Main image */}
              <div className="relative">
                <img
                  src={aboutInfo.image}
                  alt={aboutInfo.name}
                  className="w-full max-w-md mx-auto rounded-2xl shadow-2xl"
                />
                
                {/* Floating elements */}
                <div className="absolute -top-8 -left-8 bg-gradient-to-r from-blue-500 to-purple-500 text-white p-4 rounded-xl shadow-lg transform -rotate-6 hover:rotate-0 transition-transform duration-300">
                  <Zap className="h-6 w-6 mb-2" />
                  <div className="font-bold">Criativo</div>
                  <div className="text-sm opacity-90">& Inovador</div>
                </div>
                
                <div className="absolute -bottom-6 -right-6 bg-gradient-to-r from-purple-500 to-pink-500 text-white p-4 rounded-xl shadow-lg transform rotate-6 hover:rotate-0 transition-transform duration-300">
                  <Code className="h-6 w-6 mb-2" />
                  <div className="font-bold">Técnico</div>
                  <div className="text-sm opacity-90">& Detalhista</div>
                </div>
              </div>
            </div>

            {/* Background elements */}
            <div className="absolute inset-0 bg-gradient-to-r from-blue-500/10 to-purple-500/10 rounded-2xl blur-3xl scale-110"></div>
          </div>
        </div>

        {/* Process Section */}
        <div className="mt-20">
          <h3 className="text-3xl font-bold text-white text-center mb-12">
            Meu processo de
            <span className="bg-gradient-to-r from-blue-400 to-purple-400 bg-clip-text text-transparent"> trabalho</span>
          </h3>
          
          <div className="grid md:grid-cols-4 gap-8">
            {[
              {
                step: '01',
                title: 'Briefing',
                description: 'Entendo sua visão, estilo musical e objetivos do projeto'
              },
              {
                step: '02',
                title: 'Conceito',
                description: 'Desenvolvo conceitos visuais alinhados com sua identidade'
              },
              {
                step: '03',
                title: 'Criação',
                description: 'Executo o design com atenção aos detalhes e qualidade'
              },
              {
                step: '04',
                title: 'Entrega',
                description: 'Finalizo e entrego todos os arquivos nas especificações'
              }
            ].map((process, index) => (
              <div key={index} className="text-center group">
                <div className="bg-gradient-to-r from-blue-500 to-purple-500 text-white w-16 h-16 rounded-full flex items-center justify-center text-xl font-bold mx-auto mb-4 group-hover:scale-110 transition-transform duration-300">
                  {process.step}
                </div>
                <h4 className="text-xl font-bold text-white mb-2">{process.title}</h4>
                <p className="text-gray-300">{process.description}</p>
              </div>
            ))}
          </div>
        </div>
      </div>
    </section>
  );
};

export default About;