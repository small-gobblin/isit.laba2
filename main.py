from modules.knowledge_base import KnowledgeBase
from modules.working_memory import WorkingMemory
from modules.conflict_resolver import PriorityConflictResolver, SpecificityConflictResolver
from modules.inference_engine import InferenceEngine
from modules.explanation import ExplanationModule


def ask_int(prompt) -> int:
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Ошибка: введите целое число.")


def ask_choice(prompt, options):
    while True:
        ans = input(prompt).strip().lower()
        if ans in options:
            return ans
        print(f"Ошибка: выберите из {options}")


if __name__ == "__main__":
    wm = WorkingMemory()
    kb = KnowledgeBase('knowledge_base.json')

    # Ввод данных
    print("--- Система подбора одежды по погоде ---")
    temp = ask_int("Введите температуру воздуха (C): ")
    wm.assert_fact("temp", temp)

    wind = ask_int("Введите скорость ветра (м/с): ")
    wm.assert_fact("wind_speed", wind)

    prec = ask_choice("Введите тип осадков (дождь/снег/нет): ", ["дождь", "снег", "нет"])
    wm.assert_fact("precip", prec)

    # Запуск МЛВ с использованием стратегии специфичности (аналог CLIPS)
    engine = InferenceEngine(kb, wm, SpecificityConflictResolver())
    engine.run_forward_chaining()

    # Результат
    clothes = wm.get_fact("clothes") or "не определена"
    shoes = wm.get_fact("shoes") or "не определена"
    acc = wm.get_fact("accessory") or "нет"

    print("\n" + "=" * 30)
    print(f"ИТОГОВАЯ РЕКОМЕНДАЦИЯ:")
    print(f"Верхняя одежда: {clothes}")
    print(f"Обувь: {shoes}")
    print(f"Аксессуары: {acc}")
    print("=" * 30)

    # Объяснение
    expl = ExplanationModule(engine.execution_log)
    print("\n" + expl.explain())