"""
PostgreSQL Database Setup for RPS CRM
Configuration script for production database
"""

import psycopg2
from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT
import os
from dotenv import load_dotenv

def setup_postgres_databases():
    """Create PostgreSQL databases for RPS CRM"""
    
    # Load environment variables
    load_dotenv()
    
    # Database configurations
    databases = [
        {
            'name': os.getenv('DB_NAME', 'rps_crm_main'),
            'description': 'Main CRM database'
        },
        {
            'name': os.getenv('DB_COMMERCIAL_NAME', 'rps_commercial'),
            'description': 'Commercial data database'
        },
        {
            'name': os.getenv('DB_HR_NAME', 'rps_hr'),
            'description': 'HR data database'
        },
        {
            'name': os.getenv('DB_RPS_ANONYMOUS_NAME', 'rps_anonymous'),
            'description': 'Anonymized data database'
        },
        {
            'name': os.getenv('DB_CLINICAL_NAME', 'rps_clinical'),
            'description': 'Clinical data database'
        }
    ]
    
    try:
        # Connect to PostgreSQL server (without specifying database)
        conn = psycopg2.connect(
            host=os.getenv('DB_HOST', 'localhost'),
            port=os.getenv('DB_PORT', '5432'),
            user=os.getenv('DB_USER', 'postgres'),
            password=os.getenv('DB_PASSWORD'),
            database='postgres'  # Connect to default database
        )
        conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)
        cursor = conn.cursor()
        
        print("🗄️ Setting up PostgreSQL databases...")
        
        for db in databases:
            try:
                # Check if database exists
                cursor.execute("SELECT 1 FROM pg_database WHERE datname = %s", (db['name'],))
                if cursor.fetchone():
                    print(f"✅ Database '{db['name']}' already exists")
                else:
                    # Create database
                    cursor.execute(f'CREATE DATABASE "{db["name"]}"')
                    print(f"✅ Created database '{db['name']}' - {db['description']}")
            except psycopg2.Error as e:
                print(f"❌ Error creating database '{db['name']}': {e}")
        
        # Test connections
        print("\n🔍 Testing database connections...")
        for db in databases:
            try:
                test_conn = psycopg2.connect(
                    host=os.getenv('DB_HOST', 'localhost'),
                    port=os.getenv('DB_PORT', '5432'),
                    user=os.getenv('DB_USER', 'postgres'),
                    password=os.getenv('DB_PASSWORD'),
                    database=db['name']
                )
                test_conn.close()
                print(f"✅ Connection to '{db['name']}' successful")
            except psycopg2.Error as e:
                print(f"❌ Connection to '{db['name']}' failed: {e}")
        
        cursor.close()
        conn.close()
        
        print("\n🎉 PostgreSQL setup completed!")
        
    except psycopg2.Error as e:
        print(f"❌ PostgreSQL connection error: {e}")
        print("\n💡 Make sure PostgreSQL is running and check your .env configuration")

def create_database_router():
    """Create database router configuration"""
    
    router_config = '''
"""
Database Router for RPS CRM
Routes database queries to appropriate databases based on app
"""

class DatabaseRouter:
    """
    Database router for RPS CRM multi-database setup
    """
    
    route_app_labels = {
        'core': 'default',
        'users': 'default',
        'authentication': 'default',
        'crm': 'commercial',
        'sales': 'commercial', 
        'agenda': 'default',
        'rps': 'rps_anonymous',
        'hr': 'hr',
        'reporting': 'default',
        'prevention': 'default',
        'alerts': 'default'
    }
    
    def db_for_read(self, model, **hints):
        """
        Suggest the database to read from.
        """
        if model._meta.app_label in self.route_app_labels:
            return self.route_app_labels[model._meta.app_label]
        return None
    
    def db_for_write(self, model, **hints):
        """
        Suggest the database to write to.
        """
        if model._meta.app_label in self.route_app_labels:
            return self.route_app_labels[model._meta.app_label]
        return None
    
    def allow_relation(self, obj1, obj2, **hints):
        """
        Allow relations if models are in the same database.
        """
        db_set = {'default', 'commercial', 'hr', 'rps_anonymous', 'rps_clinical'}
        if obj1._state.db in db_set and obj2._state.db in db_set:
            return True
        return None
    
    def allow_migrate(self, db, app_label, model_name=None, **hints):
        """
        Determine if migration is allowed on database.
        """
        if app_label in self.route_app_labels:
            return self.route_app_labels[app_label] == db
        return db == 'default'
'''
    
    with open('apps/core/routers.py', 'w') as f:
        f.write(router_config)
    
    print("✅ Database router configuration created")

if __name__ == "__main__":
    print("🔧 PostgreSQL Setup for RPS CRM")
    print("=" * 50)
    
    setup_postgres_databases()
    create_database_router()
    
    print("\n📝 Next steps:")
    print("1. Update your .env file with PostgreSQL credentials")
    print("2. Run: python manage.py migrate --database=default")
    print("3. Run: python manage.py migrate --database=commercial")
    print("4. Run: python manage.py migrate --database=hr")
    print("5. Run: python manage.py migrate --database=rps_anonymous")
    print("6. Run: python manage.py migrate --database=rps_clinical")
