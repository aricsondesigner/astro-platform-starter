import React from "react";
import "./App.css";
import Header from "./components/Header";
import Hero from "./components/Hero";
import Portfolio from "./components/Portfolio";
import Templates from "./components/Templates";
import About from "./components/About";
import Testimonials from "./components/Testimonials";
import Contact from "./components/Contact";
import Footer from "./components/Footer";

function App() {
  return (
    <div className="App bg-black min-h-screen">
      <Header />
      <Hero />
      <Portfolio />
      <Templates />
      <About />
      <Testimonials />
      <Contact />
      <Footer />
    </div>
  );
}

export default App;