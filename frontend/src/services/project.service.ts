import { IHttpService, IHttpPromise } from 'angular';
import { Project, ProjectQueryParams } from '../models/types';

export class ProjectService {
    static $inject = ['$http'];
    private apiUrl = '/projects';

    constructor(private $http: IHttpService) {}

    getProjects(params: ProjectQueryParams): IHttpPromise<Project[]> {
        return this.$http.get(this.apiUrl, { params });
    }
}
