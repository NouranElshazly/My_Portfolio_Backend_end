"""
Management command to seed the database with sample portfolio data.
Run: python manage.py seed_data
"""
from django.core.management.base import BaseCommand
from portfolio_api.core.models import AboutProfile
from portfolio_api.projects.models import Project, Technology
from portfolio_api.skills.models import Skill, SkillCategory


class Command(BaseCommand):
    help = "Seed the database with sample portfolio data"

    def handle(self, *args, **options):
        self.stdout.write("🌱 Seeding database...")

        # ── About ─────────────────────────────────────────────────────────────
        AboutProfile.objects.all().delete()
        AboutProfile.objects.create(
            name="Ahmed Hassan",
            title="Full Stack Developer",
            bio=(
                "I'm a passionate Full Stack Developer with expertise in Python, Django, "
                "React, and Next.js. I love crafting clean APIs and intuitive user interfaces "
                "that solve real problems. From designing scalable database schemas to polishing "
                "pixel-perfect frontends, I bring ideas to life end-to-end."
            ),
            bio_short="Full Stack Developer specializing in Python, Django, React & Next.js.",
            email="ahmed@example.com",
            phone="+20 100 000 0000",
            location="Cairo, Egypt",
            github_url="https://github.com/ahmedhassan",
            linkedin_url="https://linkedin.com/in/ahmedhassan",
            years_of_experience=3,
            is_available=True,
        )
        self.stdout.write(self.style.SUCCESS("  ✅ AboutProfile created"))

        # ── Technologies ──────────────────────────────────────────────────────
        tech_data = [
            ("Python", "python", "#3776AB"),
            ("Django", "django", "#092E20"),
            ("Django REST Framework", "drf", "#A30000"),
            ("React", "react", "#61DAFB"),
            ("Next.js", "nextjs", "#000000"),
            ("TypeScript", "typescript", "#3178C6"),
            ("Tailwind CSS", "tailwind", "#06B6D4"),
            ("PostgreSQL", "postgresql", "#4169E1"),
            ("Redis", "redis", "#DC382D"),
            ("Docker", "docker", "#2496ED"),
            ("Git", "git", "#F05032"),
        ]
        techs = {}
        for name, icon, color in tech_data:
            t, _ = Technology.objects.get_or_create(
                name=name, defaults={"icon": icon, "color": color}
            )
            techs[name] = t
        self.stdout.write(self.style.SUCCESS(f"  ✅ {len(tech_data)} Technologies created"))

        # ── Projects ──────────────────────────────────────────────────────────
        Project.objects.all().delete()
        projects_data = [
            {
                "title": "E-Commerce Platform",
                "slug": "ecommerce-platform",
                "short_description": "Full-stack e-commerce with cart, payments, and admin dashboard.",
                "description": "A complete e-commerce solution built with Django backend and React frontend. Features include product catalog, shopping cart, Stripe payment integration, order tracking, and a comprehensive admin dashboard.",
                "techs": ["Django", "Django REST Framework", "React", "PostgreSQL", "Redis"],
                "github_url": "https://github.com",
                "live_url": "https://example.com",
                "status": "completed",
                "is_featured": True,
                "order": 1,
            },
            {
                "title": "Task Management API",
                "slug": "task-management-api",
                "short_description": "REST API with JWT auth, filtering, and team collaboration features.",
                "description": "A robust REST API built with Django REST Framework for managing tasks and projects. Includes JWT authentication, role-based permissions, real-time notifications via WebSocket, and advanced filtering.",
                "techs": ["Python", "Django", "Django REST Framework", "PostgreSQL", "Docker"],
                "github_url": "https://github.com",
                "live_url": "",
                "status": "completed",
                "is_featured": True,
                "order": 2,
            },
            {
                "title": "Portfolio CMS",
                "slug": "portfolio-cms",
                "short_description": "This very portfolio — built with Next.js 14 and Django REST API.",
                "description": "A dynamic developer portfolio with a Django REST API backend and Next.js 14 App Router frontend. Fully manageable via Django admin with ISR for fast load times.",
                "techs": ["Next.js", "TypeScript", "Django", "Django REST Framework", "Tailwind CSS"],
                "github_url": "https://github.com",
                "live_url": "https://example.com",
                "status": "completed",
                "is_featured": True,
                "order": 3,
            },
        ]
        for p in projects_data:
            proj, _ = Project.objects.get_or_create(
                slug=p["slug"],
                defaults={
                    "title": p["title"],
                    "short_description": p["short_description"],
                    "description": p["description"],
                    "github_url": p["github_url"],
                    "live_url": p["live_url"],
                    "status": p["status"],
                    "is_featured": p["is_featured"],
                    "order": p["order"],
                },
            )
            proj.technologies.set([techs[t] for t in p["techs"] if t in techs])
        self.stdout.write(self.style.SUCCESS(f"  ✅ {len(projects_data)} Projects created"))

        # ── Skills ────────────────────────────────────────────────────────────
        Skill.objects.all().delete()
        SkillCategory.objects.all().delete()
        skills_data = {
            "Backend": [
                ("Python", 92, True),
                ("Django", 90, True),
                ("Django REST Framework", 88, True),
                ("PostgreSQL", 82, False),
                ("Redis", 72, False),
            ],
            "Frontend": [
                ("React.js", 88, True),
                ("Next.js", 85, True),
                ("TypeScript", 80, True),
                ("Tailwind CSS", 90, False),
                ("HTML & CSS", 95, False),
            ],
            "DevOps & Tools": [
                ("Git & GitHub", 90, False),
                ("Docker", 72, False),
                ("Linux / Bash", 75, False),
                ("REST API Design", 88, True),
            ],
        }
        for i, (cat_name, skills) in enumerate(skills_data.items()):
            cat = SkillCategory.objects.create(name=cat_name, order=i)
            for j, (skill_name, pct, featured) in enumerate(skills):
                Skill.objects.create(
                    category=cat,
                    name=skill_name,
                    percentage=pct,
                    level=min(5, round(pct / 20)),
                    is_featured=featured,
                    order=j,
                )
        total_skills = sum(len(s) for s in skills_data.values())
        self.stdout.write(self.style.SUCCESS(f"  ✅ {total_skills} Skills across {len(skills_data)} categories"))

        self.stdout.write(self.style.SUCCESS("\n🎉 Database seeded successfully!"))
        self.stdout.write("👉 Create a superuser: python manage.py createsuperuser")
        self.stdout.write("👉 Admin panel: http://localhost:8000/admin/")
        self.stdout.write("👉 API docs:    http://localhost:8000/api/docs/")
