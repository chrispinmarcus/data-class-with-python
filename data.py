from dataclasses import dataclass, field

@dataclass(frozen=True)

class person:
    name: str
    age: int
    password: str = field(repr=False)
    is_alive: bool = True

    def __post_init__(self):
        if self.age < 0:
            raise ValueError("Age cannot be negetive!")

person1 = person("Spongebob", 35,"mango")
person2 = person("Patrick", 30, "banana")


print(person1)
print(person2)
print(person2 == person1)
