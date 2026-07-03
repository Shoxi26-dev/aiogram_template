from app.db.models import User, Service, Master, App
from app.db.models import async_session
from sqlalchemy import select

async def get_services():
    async with async_session() as session:
        return await session.scalars(select(Service))


async def set_user(
        name: str,
        user_phone: str
):
    async with async_session() as session:
        user = await session.scalar(select(User).where(User.phone_number == user_phone))

        if not user:
            session.add(User(name=name, phone_number=user_phone))
            await session.commit()


async def set_application(
        name: str,
        user_phone: str,
        master_name: str,
        service_name: str
):
    async with async_session() as session:
        user = await session.scalar(select(User).where(User.phone_number == user_phone))

        if not user:
            user = User(name=name, phone_number=user_phone)
            session.add(user)
            await session.flush()
        
        
        master = await session.scalar(select(Master).where(Master.name == master_name))
        
        
        service = await session.scalar(select(Service).where(Service.style == service_name))
        
        
        if master and service:
            app = App(user_id=user.id, master_id=master.id, service_id=service.id)
            session.add(app)
            await session.commit()


async def get_masters():
    async with async_session() as session:
        masters = await session.scalars(select(Master))
        return masters
