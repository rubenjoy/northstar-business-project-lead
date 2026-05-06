import { IHttpService, IHttpPromise } from 'angular';
import { Project, ProjectQueryParams, PaginatedResponse } from '../models/types';

export class ProjectService {
    static $inject = ['$http'];
    private apiUrl = '/api/projects';

    constructor(private $http: IHttpService) {}

    getProjects(params: ProjectQueryParams): IHttpPromise<PaginatedResponse<Project>> {
        const cleanParams: any = {};
        if (params.area) cleanParams.area = params.area;
        if (params.keyword) cleanParams.keyword = params.keyword;
        if (params.page) cleanParams.page = params.page;
        if (params.per_page) cleanParams.per_page = params.per_page;
        
        return this.$http.get(this.apiUrl, { params: cleanParams });
    }

    getProjectById(id: string): IHttpPromise<Project> {
        return this.$http.get(`${this.apiUrl}/${id}`);
    }
}
