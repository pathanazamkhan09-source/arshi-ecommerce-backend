from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.category_repository import CategoryRepository
from app.utils.category_master import get_category_meta


class CategoryService:

    @staticmethod
    async def get_categories(db: AsyncSession):
        categories = await CategoryRepository.get_active_all(db)

        return {
            "success": True,
            "status_code": 200,
            "message": "Categories fetched successfully",
            "data": [
                {
                    "id": str(category.id),
                    "name": category.name,
                    "icon": category.icon or get_category_meta(category.name)["icon"],
                    "slug": category.slug,
                    "description": category.description or get_category_meta(category.name).get("description"),
                    "accent": get_category_meta(category.name).get("accent"),
                }
                for category in categories
            ],
        }
