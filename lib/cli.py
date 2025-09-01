# cli.py
import click
from database import SessionLocal, engine
from models import Base, User  # Import your models

# Initialize database
Base.metadata.create_all(bind=engine)

@click.group()
def cli():
    """Assistant CLI Application"""
    pass

@cli.command()
@click.option('--name', prompt='User name', help='Name of the user')
@click.option('--email', prompt='User email', help='Email of the user')
def add_user(name, email):
    """Add a new user"""
    db = SessionLocal()
    try:
        user = User(name=name, email=email)
        db.add(user)
        db.commit()
        click.echo(f"User {name} added successfully!")
    except Exception as e:
        db.rollback()
        click.echo(f"Error: {e}")
    finally:
        db.close()

# Add more CLI commands as needed

if __name__ == '__main__':
    cli()