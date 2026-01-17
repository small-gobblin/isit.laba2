class ConflictResolver:
    """Базовый класс для разрешения конфликтов."""
    def resolve(self, matched_rules):
        raise NotImplementedError

class PriorityConflictResolver(ConflictResolver):
    """Стратегия: Выбор по максимальному приоритету."""
    def resolve(self, matched_rules):
        # Выбираем правило с наибольшим значением priority
        return max(matched_rules, key=lambda r: r.priority)

class SpecificityConflictResolver(ConflictResolver):
    """Стратегия: Выбор по специфичности (количество условий)."""
    def resolve(self, matched_rules):
        # Приоритет отдается правилам, имеющим больше условий (Specificity).
        # Если количество условий равно, выбирается правило с более высоким приоритетом.
        return max(matched_rules, key=lambda r: (r.specificity(), r.priority))

class RecencyConflictResolver(ConflictResolver):
    """Стратегия: Новизна (выбор последнего добавленного правила)."""
    def resolve(self, matched_rules):
        # Выбор последнего правила из списка активированных (находящихся в конфликтном наборе)
        return matched_rules[-1]