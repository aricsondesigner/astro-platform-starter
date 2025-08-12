# 📋 Contratos de API - Portfólio Musical

## 🎯 **Dados Mockados que serão migrados para Backend**

### 📁 **Arquivo: /frontend/src/data/mock.js**
- `portfolioProjects` - Array de projetos do portfólio
- `templates` - Array de templates para venda
- `categories` - Categorias de produtos
- `testimonials` - Depoimentos de clientes
- `aboutInfo` - Informações pessoais
- `contactInfo` - Informações de contato

---

## 🗄️ **Modelos MongoDB**

### 1. **Project** (Portfólio)
```javascript
{
  _id: ObjectId,
  title: String,
  category: String, // agenda, capa, flyer, streaming, social, logo
  description: String,
  image: String, // URL da imagem
  client: String,
  year: String,
  tags: [String],
  featured: Boolean,
  createdAt: Date,
  updatedAt: Date
}
```

### 2. **Template** (Produtos para venda)
```javascript
{
  _id: ObjectId,
  title: String,
  category: String,
  description: String,
  image: String,
  price: Number,
  format: String, // PSD, AI, Figma, etc.
  features: [String],
  downloadLink: String,
  active: Boolean,
  sales: Number,
  rating: Number,
  createdAt: Date,
  updatedAt: Date
}
```

### 3. **Contact** (Mensagens de contato)
```javascript
{
  _id: ObjectId,
  name: String,
  email: String,
  band: String,
  project: String, // tipo do projeto
  message: String,
  status: String, // pending, replied, closed
  createdAt: Date,
  updatedAt: Date
}
```

### 4. **Order** (Pedidos de templates)
```javascript
{
  _id: ObjectId,
  customerEmail: String,
  customerName: String,
  items: [{
    templateId: ObjectId,
    title: String,
    price: Number
  }],
  total: Number,
  status: String, // pending, paid, delivered
  paymentMethod: String,
  createdAt: Date,
  updatedAt: Date
}
```

### 5. **Admin** (Configurações do site)
```javascript
{
  _id: ObjectId,
  about: {
    name: String,
    title: String,
    description: String,
    skills: [String],
    image: String
  },
  contact: {
    email: String,
    phone: String,
    location: String,
    social: Object
  },
  stats: {
    projectsCompleted: Number,
    yearsExperience: Number,
    bandsServed: Number,
    templatesCreated: Number
  }
}
```

---

## 🛠️ **Endpoints da API**

### **📂 Projects (Portfólio)**
- `GET /api/projects` - Listar todos os projetos
- `GET /api/projects?category=capa` - Filtrar por categoria
- `GET /api/projects/:id` - Obter projeto específico
- `POST /api/projects` - Criar novo projeto (admin)
- `PUT /api/projects/:id` - Atualizar projeto (admin)
- `DELETE /api/projects/:id` - Deletar projeto (admin)

### **🛒 Templates (Produtos)**
- `GET /api/templates` - Listar todos os templates
- `GET /api/templates?category=flyer` - Filtrar por categoria
- `GET /api/templates/:id` - Obter template específico
- `POST /api/templates` - Criar novo template (admin)
- `PUT /api/templates/:id` - Atualizar template (admin)
- `DELETE /api/templates/:id` - Deletar template (admin)

### **📧 Contact (Contato)**
- `POST /api/contact` - Enviar mensagem de contato
- `GET /api/contact` - Listar mensagens (admin)
- `PUT /api/contact/:id` - Marcar como respondida (admin)

### **🛍️ Orders (Pedidos)**
- `POST /api/orders` - Criar novo pedido
- `GET /api/orders` - Listar pedidos (admin)
- `GET /api/orders/:id` - Obter pedido específico
- `PUT /api/orders/:id/status` - Atualizar status do pedido

### **⚙️ Admin (Configurações)**
- `GET /api/admin/settings` - Obter configurações do site
- `PUT /api/admin/settings` - Atualizar configurações
- `GET /api/admin/stats` - Obter estatísticas do dashboard

---

## 🔄 **Integração Frontend ↔ Backend**

### **1. Substituir mock.js**
- **Antes**: `import { portfolioProjects } from '../data/mock'`
- **Depois**: `const response = await axios.get('/api/projects')`

### **2. Hooks de dados**
```javascript
// useProjects.js
const useProjects = (category = null) => {
  const [projects, setProjects] = useState([]);
  const [loading, setLoading] = useState(true);
  
  useEffect(() => {
    fetchProjects(category);
  }, [category]);
  
  const fetchProjects = async (cat) => {
    const url = cat ? `/api/projects?category=${cat}` : '/api/projects';
    const response = await axios.get(url);
    setProjects(response.data);
    setLoading(false);
  };
  
  return { projects, loading, refetch: fetchProjects };
};
```

### **3. Componentes a serem atualizados**
- **Portfolio.jsx**: Trocar mock por API call
- **Templates.jsx**: Trocar mock por API call  
- **Contact.jsx**: Integrar POST /api/contact
- **About.jsx**: Obter dados de /api/admin/settings
- **Hero.jsx**: Usar stats reais da API

### **4. Estados de Loading**
- Adicionar skeletons/loading states
- Tratamento de erro para falhas da API
- Mensagens de sucesso/erro para formulários

---

## 🔐 **Segurança e Validação**

### **Validação de Dados**
- Pydantic models para validação
- Sanitização de inputs
- Validação de email
- Limitação de tamanho de arquivos

### **Rate Limiting**
- Limitar mensagens de contato: 5 por hora por IP
- Limitar criação de pedidos: 10 por hora por IP

---

## 📤 **Upload de Arquivos**
- Endpoint: `POST /api/upload`
- Tipos aceitos: JPG, PNG, PDF
- Tamanho máximo: 10MB
- Armazenamento: MongoDB GridFS ou local storage

---

## ✅ **Checklist de Implementação**

### **Backend**
- [ ] Modelos MongoDB (Project, Template, Contact, Order, Admin)
- [ ] Endpoints CRUD para Projects
- [ ] Endpoints CRUD para Templates  
- [ ] Endpoint de Contact
- [ ] Sistema de Upload
- [ ] Validação e tratamento de erros
- [ ] Seed data (migrar do mock.js)

### **Frontend Integration**
- [ ] Hooks customizados (useProjects, useTemplates)
- [ ] Atualizar Portfolio.jsx
- [ ] Atualizar Templates.jsx
- [ ] Atualizar Contact.jsx (POST funcional)
- [ ] Atualizar About.jsx e Hero.jsx
- [ ] Loading states e error handling
- [ ] Remover dependência do mock.js

### **Funcionalidades Extras**
- [ ] Dashboard admin básico
- [ ] Sistema de carrinho funcional
- [ ] Notificações por email
- [ ] Estatísticas em tempo real

---

## 🚀 **Ordem de Implementação**

1. **Backend Models** - Criar estrutura MongoDB
2. **Seed Data** - Popular com dados do mock
3. **API Endpoints** - Implementar rotas essenciais
4. **Frontend Hooks** - Criar abstrações para API
5. **Component Updates** - Integrar componentes com API
6. **Testing** - Testar todas as funcionalidades
7. **Polish** - Loading states, error handling, UX

---

## 💡 **Observações Importantes**

- **CORS**: Já configurado no backend atual
- **Environment Variables**: MONGO_URL já configurada
- **API Prefix**: Manter `/api/` prefix para todas as rotas
- **Error Handling**: Retornar sempre JSON com error messages
- **Consistent Response**: Sempre retornar { success: boolean, data: any, message: string }