class ParkingSystem:
    def __init__(self, big: int, medium: int, small: int):
        self.slots = {1: big, 2: medium, 3: small}

    def addCar(self, carType: int) -> bool:
        if self.slots[carType] > 0:
            self.slots[carType] -= 1
            return True
        return False


class Bank:
    def __init__(self, balance: list[int]):
        self.balance = balance
        self.n = len(balance)

    def _is_valid(self, account: int) -> bool:
        return 1 <= account <= self.n

    def transfer(self, account1: int, account2: int, money: int) -> bool:
        if not (self._is_valid(account1) and self._is_valid(account2)):
            return False
        if self.balance[account1 - 1] < money:
            return False
        self.balance[account1 - 1] -= money
        self.balance[account2 - 1] += money
        return True

    def deposit(self, account: int, money: int) -> bool:
        if not self._is_valid(account):
            return False
        self.balance[account - 1] += money
        return True

    def withdraw(self, account: int, money: int) -> bool:
        if not self._is_valid(account) or self.balance[account - 1] < money:
            return False
        self.balance[account - 1] -= money
        return True


class DNASequence:
    def __init__(self, seq_id: str, sequence: str):
        self.seq_id = seq_id
        self.sequence = sequence.upper().strip()

    def gc_content(self) -> float:
        if not self.sequence:
            return 0.0
        gc_count = self.sequence.count("G") + self.sequence.count("C")
        return round((gc_count / len(self.sequence)) * 100, 2)

    def reverse_complement(self) -> str:
        complement = str.maketrans("ATCG", "TAGC")
        return self.sequence.translate(complement)[::-1]


class Variant:
    __slots__ = ("chrom", "pos", "ref", "alt")

    def __init__(self, chrom: str, pos: int, ref: str, alt: str):
        self.chrom = chrom
        self.pos = pos
        self.ref = ref
        self.alt = alt

    def __eq__(self, other) -> bool:
        if not isinstance(other, Variant):
            return False
        return (
            self.chrom == other.chrom
            and self.pos == other.pos
            and self.ref == other.ref
            and self.alt == other.alt
        )


class Cohort:
    def __init__(self, patients: list):
        self.patients = patients

    def __len__(self) -> int:
        return len(self.patients)


class Sample:
    def __init__(self, sample_id: str, age: int):
        self.sample_id = sample_id
        self.age = age

    def __str__(self) -> str:
        return f"Образец {self.sample_id} (возраст: {self.age})"

    def __repr__(self) -> str:
        return f"Sample(sample_id={self.sample_id!r}, age={self.age!r})"
