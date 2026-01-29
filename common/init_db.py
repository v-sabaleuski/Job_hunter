# Пример абстрактного скрипта для тестирования БД
from common.database import engine, SessionLocal
from common.models import Company, SearchConfig, Base

def run_test():
    # 1. Создаем таблицы в автоматическом режиме
    print("Создание таблиц...")
    Base.metadata.create_all(bind=engine)

    # 2. Открываем сессию (Unit of Work)
    with SessionLocal() as session:
        try:
            # Создаем экземпляр компании
            new_company = Company(
                name="Test Corp",
                internal_code="test_corp_id"
            )
            
            # Добавляем в сессию (пока только в память Python)
            session.add(new_company)
            # flush() позволяет получить ID компании, не завершая транзакцию
            session.flush()

            # Создаем конфигурацию поиска для этой компании
            config = SearchConfig(
                company_id=new_company.id,
                endpoint_path="/api/v1/jobs",
                query_params={"q": "developer", "limit": 10}
            )
            
            session.add(config)
            
            # 3. Фиксация изменений в БД
            session.commit()
            print("Тестовые данные успешно записаны!")
            
        except Exception as e:
            session.rollback()
            print(f"Ошибка при тесте: {e}")

if __name__ == "__main__":
    run_test()