"""
Seed script to populate database with initial data from mock.js
"""
import asyncio
from datetime import datetime
from database import connect_to_mongo, close_mongo_connection, projects_repo, templates_repo, admin_repo

# Mock data equivalent to frontend mock.js
PORTFOLIO_PROJECTS = [
    {
        "title": "Metal Fever - Agenda 2024",
        "category": "agenda",
        "description": "Design de agenda anual para banda de metal com datas de shows e festivais",
        "image": "https://images.unsplash.com/photo-1493225457124-a3eb161ffa5f?w=600&h=800&fit=crop",
        "client": "Metal Fever Band",
        "year": "2024",
        "tags": ["agenda", "metal", "shows"],
        "featured": True
    },
    {
        "title": "Acoustic Dreams - EP Cover",
        "category": "capa",
        "description": "Capa do EP 'Midnight Sessions' com arte minimalista e elegante",
        "image": "https://images.unsplash.com/photo-1514320291840-2e0a9bf2a9ae?w=600&h=800&fit=crop",
        "client": "Acoustic Dreams",
        "year": "2024",
        "tags": ["capa", "EP", "acústico"],
        "featured": False
    },
    {
        "title": "Rock Festival - Flyer Digital",
        "category": "flyer",
        "description": "Flyer promocional para festival de rock com 3 dias de evento",
        "image": "https://images.unsplash.com/photo-1524368535928-5b5e00ddc76b?w=600&h=800&fit=crop",
        "client": "Rock Festival São Paulo",
        "year": "2024",
        "tags": ["flyer", "festival", "rock"],
        "featured": True
    },
    {
        "title": "Jazz Nights - Streaming Banner",
        "category": "streaming",
        "description": "Banner para Spotify e Apple Music da série 'Jazz Nights Live'",
        "image": "https://images.unsplash.com/photo-1415201364774-f6f0bb35f28f?w=600&h=800&fit=crop",
        "client": "Jazz Collective",
        "year": "2024",
        "tags": ["streaming", "jazz", "banner"],
        "featured": False
    },
    {
        "title": "Electronic Vibes - Album Art",
        "category": "capa",
        "description": "Arte do álbum completo com conceito futurista e neon",
        "image": "https://images.unsplash.com/photo-1571974599782-87624638275c?w=600&h=800&fit=crop",
        "client": "DJ ProWave",
        "year": "2024",
        "tags": ["capa", "eletrônica", "album"],
        "featured": True
    },
    {
        "title": "Indie Pop - Show Flyer",
        "category": "flyer",
        "description": "Flyer para show intimate de banda indie pop em casa de shows",
        "image": "https://images.unsplash.com/photo-1506157786151-b8491531f063?w=600&h=800&fit=crop",
        "client": "The Indie Collective",
        "year": "2024",
        "tags": ["flyer", "indie", "show"],
        "featured": False
    }
]

TEMPLATES = [
    {
        "title": "Template Agenda de Shows",
        "category": "agenda",
        "description": "Template editável para agenda anual de bandas com espaços para datas e locais",
        "image": "https://images.unsplash.com/photo-1611348586804-61bf6c080437?w=400&h=600&fit=crop",
        "price": 29.90,
        "format": "PSD",
        "features": ["Totalmente editável", "Fonte incluída", "Instruções de uso", "Mockup grátis"],
        "active": True,
        "sales": 15,
        "rating": 4.8
    },
    {
        "title": "Pack Capas de CD/EP",
        "category": "capa",
        "description": "5 templates diferentes para capas de álbuns e EPs em vários estilos musicais",
        "image": "https://images.unsplash.com/photo-1493225457124-a3eb161ffa5f?w=400&h=600&fit=crop",
        "price": 49.90,
        "format": "PSD + AI",
        "features": ["5 designs únicos", "Resolução alta", "Fontes incluídas", "Guia de cores"],
        "active": True,
        "sales": 32,
        "rating": 4.9
    },
    {
        "title": "Flyer Festival Pack",
        "category": "flyer",
        "description": "Conjunto de 10 templates para eventos musicais e festivais",
        "image": "https://images.unsplash.com/photo-1524368535928-5b5e00ddc76b?w=400&h=600&fit=crop",
        "price": 39.90,
        "format": "PSD",
        "features": ["10 designs", "Fácil personalização", "Print ready", "Múltiplos formatos"],
        "active": True,
        "sales": 28,
        "rating": 4.7
    },
    {
        "title": "Banner Streaming Kit",
        "category": "streaming",
        "description": "Templates para todas as plataformas: Spotify, Apple Music, YouTube",
        "image": "https://images.unsplash.com/photo-1415201364774-f6f0bb35f28f?w=400&h=600&fit=crop",
        "price": 34.90,
        "format": "PSD + PNG",
        "features": ["Multi-plataforma", "Dimensões corretas", "Smart objects", "Guia de uso"],
        "active": True,
        "sales": 19,
        "rating": 4.8
    },
    {
        "title": "Social Media Musical",
        "category": "social",
        "description": "Kit completo para redes sociais com posts, stories e banners",
        "image": "https://images.unsplash.com/photo-1571974599782-87624638275c?w=400&h=600&fit=crop",
        "price": 44.90,
        "format": "PSD + Figma",
        "features": ["30+ templates", "Stories animados", "Posts editáveis", "Cronograma grátis"],
        "active": True,
        "sales": 41,
        "rating": 4.9
    },
    {
        "title": "Logo Band Creator",
        "category": "logo",
        "description": "Templates de logotipos para bandas de todos os estilos musicais",
        "image": "https://images.unsplash.com/photo-1571330735068-16d2d3dcb7c6?w=400&h=600&fit=crop",
        "price": 54.90,
        "format": "AI + EPS",
        "features": ["20 logos únicos", "Vetoriais", "Múltiplas variações", "Manual de marca"],
        "active": True,
        "sales": 23,
        "rating": 4.8
    }
]

ADMIN_SETTINGS = {
    "about": {
        "name": "Alex Santos",
        "title": "Designer Gráfico Musical",
        "description": "Especialista em design gráfico para o mercado musical, com foco em identidade visual para bandas, capas de álbuns, materiais promocionais e templates editáveis. Trabalho com todos os gêneros musicais, desde rock e metal até eletrônica e jazz.",
        "skills": ["Adobe Photoshop", "Adobe Illustrator", "Figma", "After Effects", "Branding Musical", "Design de Capas"],
        "image": "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=400&h=500&fit=crop&crop=face",
        "experience": "5+"
    },
    "contact": {
        "email": "contato@alexsantos.design",
        "phone": "+55 11 99999-9999",
        "location": "São Paulo, Brasil",
        "social": {
            "instagram": "@alexsantos.design",
            "behance": "alexsantosdesign",
            "linkedin": "alex-santos-design"
        }
    },
    "stats": {
        "projects_completed": 150,
        "years_experience": 5,
        "bands_served": 50,
        "templates_created": 30
    }
}

async def seed_projects():
    """Seed portfolio projects"""
    print("🎨 Seeding portfolio projects...")
    
    # Clear existing projects
    await projects_repo.collection.delete_many({})
    
    for project_data in PORTFOLIO_PROJECTS:
        project_data["created_at"] = datetime.utcnow()
        project_data["updated_at"] = datetime.utcnow()
        await projects_repo.create(project_data)
    
    print(f"✅ Created {len(PORTFOLIO_PROJECTS)} portfolio projects")

async def seed_templates():
    """Seed templates"""
    print("🛒 Seeding templates...")
    
    # Clear existing templates
    await templates_repo.collection.delete_many({})
    
    for template_data in TEMPLATES:
        template_data["created_at"] = datetime.utcnow()
        template_data["updated_at"] = datetime.utcnow()
        await templates_repo.create(template_data)
    
    print(f"✅ Created {len(TEMPLATES)} templates")

async def seed_admin_settings():
    """Seed admin settings"""
    print("⚙️ Seeding admin settings...")
    
    # Clear existing settings
    await admin_repo.collection.delete_many({})
    
    ADMIN_SETTINGS["updated_at"] = datetime.utcnow()
    await admin_repo.create(ADMIN_SETTINGS)
    
    print("✅ Created admin settings")

async def seed_all():
    """Seed all data"""
    try:
        await connect_to_mongo()
        print("🚀 Starting database seeding...")
        
        await seed_projects()
        await seed_templates()
        await seed_admin_settings()
        
        print("🎉 Database seeding completed successfully!")
        
    except Exception as e:
        print(f"❌ Error seeding database: {e}")
    finally:
        await close_mongo_connection()

if __name__ == "__main__":
    asyncio.run(seed_all())