<script setup lang="ts">
import { ref, onMounted } from 'vue';

interface Card_pokemon{
    id: number,
    name: string,
    hp: number,
    description: string,
}

const pokemonCards = ref<Card_pokemon[]>([]);
const api = "http://127.0.0.1:8000/api/v1/Card_pokemon/"
onMounted(async () => {
    try {
        const response = await fetch(api);
        const data = await response.json();
        pokemonCards.value = data; 
        console.log(data)
    } catch (error) {
        console.error("Error fetching pokemon:", error);
    }
});

</script>

<template>
    <main>
        <div class="content">
            <div class="card__main_content" v-for="value in pokemonCards" :key="value.id">
                <div class="id__item">{{ value.id }}</div>
                <div class="name__item">Name: {{ value.name }}</div>
                <div class="hp__item">HP: {{ value.hp }}</div>
                <div class="desctiption__item">{{ value.description }}</div>
            </div>
        </div>       
    </main>
</template>

<style scoped>
main {
    display: flex;
    justify-content: center;
    padding: 20px;
    background: #f0f0f0;
}

main > .content {
    background: white;
    max-width: 1200px;
    width: 100%;
    min-height: 500px; 
    display: flex;
    flex-wrap: wrap;
    justify-content: start;
    gap: 20px;
    padding: 20px;
}

.card__main_content {
    background: black;
    border: 2px solid gray;
    width:  calc(126px * 2.18);
    height: calc(176px * 2.18);
    color: white;
    padding: 10px;
    border-radius: 8px;
}


</style>