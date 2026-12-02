import axios from "axios";

const api = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL,
  timeout: 120000,
  headers: {
    "Content-Type": "application/json",
  },
});

export interface TotalCost {
  currency: string;
  total_cost: number;
}

export interface MonthlyCost {
  month: string;
  currency: string;
  total_cost: number;
  resources_count: number;
}

export interface TopResource {
  resource_id: string;
  resource_name: string;
  resource_group?: string;
  service_name?: string;
  region?: string;
  currency: string;
  total_cost: number;
}

export interface EnvironmentCost {
  environment: string;
  currency: string;
  total_cost: number;
  resources_count: number;
}

export interface CostVariation {
  month: string;
  service_name: string;
  currency: string;
  total_cost: number;
  previous_cost?: number;
  difference?: number;
  percentage_change?: number;
  cost_status: string;
}


export interface ChatSource {
  chunk_id: string;
  source: string;
  similarity: number;
}

export interface ChatResponse {
  answer: string;
  sources: ChatSource[];
}

export interface ChatRequest {
  question: string;
  top_k?: number;
  min_similarity?: number;
}


export const apiService = {
  async getTotalCosts(): Promise<TotalCost[]> {
    const response = await api.get("/api/v1/costs/total");
    return response.data;
 },

  async getMonthlyCosts(): Promise<MonthlyCost[]> {
    const response = await api.get("/api/v1/costs/monthly");
    return response.data;
  },

  async getTopResources(): Promise<TopResource[]> {
    const response = await api.get("/api/v1/costs/top-resources");
    return response.data;
  },

  async getEnvironmentCosts(): Promise<EnvironmentCost[]> {
    const response = await api.get("/api/v1/costs/environments");
    return response.data;
  },

  async getCostVariations(): Promise<CostVariation[]> {
    const response = await api.get("/api/v1/costs/variations");
    return response.data;
  },

  async sendChatMessage(
    request: ChatRequest
  ): Promise<ChatResponse> {
    const response = await api.post<ChatResponse>(
      "/api/v1/chat",
      request
    );

    return response.data;
  },
};